"""Safety tests for publication planning; all GitHub responses are mocked."""

import contextlib
import importlib.util
import io
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("publish_github", Path("scripts/publish_github.py"))
publisher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publisher)


class GithubSafetyTests(unittest.TestCase):
    def test_default_is_read_only_plan(self):
        with patch.object(publisher, "run") as command, patch.object(publisher, "api") as api:
            with contextlib.redirect_stdout(io.StringIO()):
                publisher.main([])
            command.assert_not_called()
            api.assert_not_called()

    def test_missing_cli_fails_before_network(self):
        with patch.object(publisher.shutil, "which", return_value=None), patch.object(publisher, "api") as api:
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(RuntimeError, "missing"):
                publisher.main(["--execute"])
            api.assert_not_called()

    def test_wrong_authenticated_account_fails_before_mutation(self):
        with patch.object(publisher.shutil, "which", return_value="gh"), \
             patch.object(publisher, "api", return_value={"login": "different-account"}) as api, \
             patch.object(publisher, "run") as command:
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(RuntimeError, "differs"):
                publisher.main(["--execute"])
            api.assert_called_once_with("user")
            command.assert_not_called()

    def test_dirty_tree_is_not_pushed(self):
        with patch.object(publisher.shutil, "which", return_value="gh"), \
             patch.object(publisher, "api", return_value={"login": "huynhtamtri2006-gif"}) as api, \
             patch.object(publisher, "run", return_value=" M README.md") as command:
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(RuntimeError, "unpublished changes"):
                publisher.main(["--execute"])
            api.assert_called_once_with("user")
            command.assert_called_once_with("git", "status", "--porcelain")

    def test_private_author_email_blocks_publication(self):
        def fake_run(*args, **kwargs):
            return "fixture@example.invalid" if args[:3] == ("git", "log", "--all") else ""

        with patch.object(publisher.shutil, "which", return_value="gh"), \
             patch.object(publisher, "api", return_value={"login": "huynhtamtri2006-gif"}) as api, \
             patch.object(publisher, "run", side_effect=fake_run), \
             patch.object(publisher, "check_repository"):
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(RuntimeError, "non-noreply"):
                publisher.main(["--execute", "--public-approved"])
            api.assert_called_once_with("user")

    def test_rerun_preserves_existing_project_progress(self):
        issue_url = "https://github.com/example/fixture/issues/1"
        state = {"project_number": 1, "project_initialized": True, "project_url": "fixture-project"}
        statuses = [{"name": name, "id": str(i)} for i, name in
                    enumerate(["To Do", "In Progress", "Review", "Done"])]

        def fake_json(*args, **kwargs):
            if args[:2] == ("project", "view"):
                return {"number": 1, "id": "project-fixture"}
            if args[:2] == ("project", "field-list"):
                return {"fields": [{"name": "Status", "id": "status-fixture", "options": statuses}]}
            if args[:2] == ("project", "item-list"):
                return {"items": [{"content": {"url": issue_url}, "status": "Review"}]}
            self.fail(f"Unexpected mutation/query: {args}")

        with patch.object(publisher, "gh_json", side_effect=fake_json), \
             patch.object(publisher, "run") as command:
            with contextlib.redirect_stdout(io.StringIO()):
                publisher.project_setup("example", "example/fixture", [issue_url], state, lambda: None)
            command.assert_called_once_with("gh", "project", "link", "1", "--owner", "example", "--repo", "example/fixture")


if __name__ == "__main__":
    unittest.main()
