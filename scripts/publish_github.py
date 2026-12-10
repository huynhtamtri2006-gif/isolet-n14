"""Publish reviewed commits and bootstrap GitHub planning with authenticated gh.

Default is a local plan. Mutations require --execute. No token handling, shell
interpolation, force pushes, collaborator invitations or deletion operations.
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_repository import main as check_repository


def run(*args, input_value=None):
    if args[0] == "git":
        args = ("git", "-c", f"safe.directory={ROOT}", *args[1:])
    result = subprocess.run(list(args), cwd=ROOT, input=input_value, capture_output=True,
                            text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"Command failed ({args[0]} {args[1]}): {result.stderr.strip()}")
    return result.stdout.strip()


def gh_json(*args, payload=None):
    output = run("gh", *args, input_value=json.dumps(payload) if payload is not None else None)
    result = json.loads(output) if output else {}
    if isinstance(result, dict) and result.get("errors"):
        raise RuntimeError("GitHub GraphQL reported an error; inspect it locally before retrying.")
    return result


def api(endpoint, payload=None):
    if payload is None:
        return gh_json("api", endpoint)
    return gh_json("api", endpoint, "--method", "POST", "--input", "-", payload=payload)


def project_setup(owner, repo, issue_urls, state, save):
    title = "ISOLET N14 - Nhom 17"
    created = False
    if state.get("project_number"):
        project = gh_json("project", "view", str(state["project_number"]), "--owner", owner, "--format", "json")
    else:
        projects = gh_json("project", "list", "--owner", owner, "--limit", "100", "--format", "json")["projects"]
        if any(project["title"] == title for project in projects):
            raise RuntimeError("A Project with the planned title already exists but is not in local state. "
                               "Inspect it manually; refusing to change an unrelated Project.")
        project = gh_json("project", "create", "--owner", owner, "--title", title, "--format", "json")
        state["project_number"] = project["number"]
        state["project_id"] = project["id"]
        state["project_url"] = project.get("url", f"https://github.com/users/{owner}/projects/{project['number']}")
        state["project_initialized"] = False
        save()
        created = True
    number = str(project["number"])
    fields = gh_json("project", "field-list", number, "--owner", owner, "--format", "json")["fields"]
    status = next(field for field in fields if field["name"] == "Status")
    desired = ["To Do", "In Progress", "Review", "Done"]
    # Configure only the new, empty project created by this script. Reruns after
    # initialization preserve human changes and item progress.
    if created or not state.get("project_initialized"):
        items = gh_json("project", "item-list", number, "--owner", owner, "--limit", "1", "--format", "json")
        if items["items"]:
            raise RuntimeError("Project has items before initialization; refusing to replace status options.")
        query = """mutation($input: UpdateProjectV2FieldInput!) {
          updateProjectV2Field(input: $input) { projectV2Field { ... on ProjectV2SingleSelectField { id name } } }
        }"""
        colors = ["GRAY", "YELLOW", "PURPLE", "GREEN"]
        options = [{"name": name, "color": color, "description": name}
                   for name, color in zip(desired, colors)]
        gh_json("api", "graphql", "--input", "-", payload={
            "query": query, "variables": {"input": {"fieldId": status["id"], "singleSelectOptions": options}}
        })
        state["project_initialized"] = True
        save()
        fields = gh_json("project", "field-list", number, "--owner", owner, "--format", "json")["fields"]
        status = next(field for field in fields if field["name"] == "Status")
    options = {option["name"]: option["id"] for option in status["options"]}
    if not set(desired).issubset(options):
        raise RuntimeError("Project Status options were changed; restore required states manually.")
    run("gh", "project", "link", number, "--owner", owner, "--repo", repo)
    items = gh_json("project", "item-list", number, "--owner", owner, "--limit", "1000", "--format", "json")["items"]
    present = {item.get("content", {}).get("url") for item in items}
    for url in issue_urls:
        if url in present:
            continue
        item = gh_json("project", "item-add", number, "--owner", owner, "--url", url, "--format", "json")
        run("gh", "project", "item-edit", "--id", item["id"], "--project-id", project["id"],
            "--field-id", status["id"], "--single-select-option-id", options["To Do"])
    print("Project:", state["project_url"])
    print("Use a Board view grouped by Status in the GitHub UI; its saved layout is a UI step.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner", default="huynhtamtri2006-gif")
    parser.add_argument("--repo", default="isolet-n14")
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--public-approved", action="store_true", help="Explicit approval to create a public repo")
    parser.add_argument("--skip-project", action="store_true", help="Publish issues without Projects permission")
    args = parser.parse_args(argv)
    plan = json.loads((ROOT / "docs/project-plan.json").read_text(encoding="utf-8"))
    repo = f"{args.owner}/{args.repo}"
    visibility = "public" if args.public_approved else "private"
    print(json.dumps({"repository": repo, "visibility": visibility, "milestones": len(plan["milestones"]),
                      "issues": len(plan["issues"]), "statuses": ["To Do", "In Progress", "Review", "Done"],
                      "execution": args.execute}, ensure_ascii=False, indent=2))
    if not args.execute:
        return
    if not shutil.which("gh"):
        raise RuntimeError("GitHub CLI is missing. Install it and run gh auth login; see docs/github-setup.md.")
    user = api("user")
    if user["login"].lower() != args.owner.lower():
        raise RuntimeError("Authenticated user differs from --owner. Verify the intended account.")
    # Checks apply to the exact committed tree, not uncommitted changes.
    if run("git", "status", "--porcelain"):
        raise RuntimeError("Working tree has unpublished changes. Review and commit them first.")
    check_repository()
    run(sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v")
    emails = run("git", "log", "--all", "--format=%ae%n%ce").splitlines()
    if any(not email.endswith("@users.noreply.github.com") for email in emails):
        raise RuntimeError("Commit history contains a non-noreply email. Review author privacy before publishing.")
    try:
        existing = api(f"repos/{repo}")
    except RuntimeError as error:
        if "404" not in str(error):
            raise
        run("gh", "repo", "create", repo, f"--{visibility}", "--description",
            "ISOLET spoken-letter classification and clustering | Group 17 - N14")
        existing = api(f"repos/{repo}")
    expected_url = f"https://github.com/{repo}.git"
    origin = subprocess.run(["git", "-c", f"safe.directory={ROOT}", "remote", "get-url", "origin"],
                            cwd=ROOT, capture_output=True, text=True)
    if origin.returncode:
        run("git", "remote", "add", "origin", expected_url)
    elif origin.stdout.strip() not in {expected_url, f"git@github.com:{repo}.git"}:
        raise RuntimeError("origin points to a different repository; refusing to replace it.")
    # Normal push fails safely if remote has diverged. No force push or reset.
    branches = ["main", "develop", "feature/data-audit", "feature/classification", "feature/clustering"]
    run("git", "push", "--set-upstream", "origin", *branches)
    state_path = ROOT / ".github-state.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"repo": repo}
    if state["repo"] != repo:
        raise RuntimeError("Local GitHub state belongs to another repository.")

    def save():
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    labels = api(f"repos/{repo}/labels?per_page=100")
    names = {label["name"] for label in labels}
    for label in plan["labels"]:
        if label["name"] not in names:
            api(f"repos/{repo}/labels", label)
    milestones = api(f"repos/{repo}/milestones?state=all&per_page=100")
    mapping = {milestone["title"]: milestone["number"] for milestone in milestones}
    for milestone in plan["milestones"]:
        if milestone["title"] not in mapping:
            created = api(f"repos/{repo}/milestones", milestone)
            mapping[milestone["title"]] = created["number"]
    issues = api(f"repos/{repo}/issues?state=all&per_page=100")
    urls = []
    for item in plan["issues"]:
        marker = f"<!-- isolet-task:{item['id']} -->"
        matches = [issue for issue in issues if marker in (issue.get("body") or "")]
        if len(matches) > 1:
            raise RuntimeError(f"Duplicate task marker: {item['id']}; inspect issues manually.")
        if matches:
            urls.append(matches[0]["html_url"])
            continue
        body = (f"{marker}\n\n{item['description']}\n\n"
                f"**Phân công đề xuất:** {item['suggested_owner']}\n\n"
                "**Hạn:** Chưa chốt; nhóm thống nhất sau.\n\n**Tiêu chí nghiệm thu**\n\n" +
                "\n".join(f"- [ ] {criterion}" for criterion in item["acceptance"]))
        payload = {"title": item["title"], "body": body, "labels": item["labels"],
                   "milestone": mapping[item["milestone"]]}
        # Only the repo owner's real username is known. Luan remains unassigned.
        if item.get("assignee"):
            payload["assignees"] = [item["assignee"]]
        issue = api(f"repos/{repo}/issues", payload)
        urls.append(issue["html_url"])
    state["issue_urls"] = urls
    state["repository_url"] = existing["html_url"]
    save()
    if not args.skip_project:
        project_setup(args.owner, repo, urls, state, save)
    print("Repository:", existing["html_url"])
    print("Actual visibility:", "private" if existing["private"] else "public")
    print("Existing repository visibility is never changed automatically.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, subprocess.CalledProcessError) as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(1)
