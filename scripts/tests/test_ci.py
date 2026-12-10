"""ci.py kit-ref: which Quaternar/qaros ref the adaptations are checked against."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ci  # noqa: E402

REPOSITORY = "https://example.invalid/qaros"


def remote_with(*refs: str):
    present = set(refs)
    return lambda repository, ref: ref in present


class KitRefTest(unittest.TestCase):
    def test_a_pull_request_uses_the_kit_branch_of_the_same_name(self):
        exists = remote_with("refs/heads/feature/x", "refs/tags/v0.10.0")
        ref, _ = ci.kit_ref(REPOSITORY, "0.10.0", pull_request_branch="feature/x", exists=exists)
        self.assertEqual(ref, "feature/x")

    def test_a_pull_request_without_a_kit_branch_uses_the_tag(self):
        exists = remote_with("refs/tags/v0.10.0")
        ref, _ = ci.kit_ref(REPOSITORY, "0.10.0", pull_request_branch="feature/x", exists=exists)
        self.assertEqual(ref, "v0.10.0")

    def test_without_branch_or_tag_the_default_branch_is_used(self):
        ref, explanation = ci.kit_ref(REPOSITORY, "0.10.0", pull_request_branch="", exists=remote_with())
        self.assertEqual(ref, "")
        self.assertIn("default branch", explanation)

    def test_outside_a_pull_request_the_tag_wins(self):
        exists = remote_with("refs/heads/main", "refs/tags/v0.10.0")
        ref, _ = ci.kit_ref(REPOSITORY, "0.10.0", pull_request_branch="", exists=exists)
        self.assertEqual(ref, "v0.10.0")


if __name__ == "__main__":
    unittest.main()
