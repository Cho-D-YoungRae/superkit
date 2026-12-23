"""prepare.py가 만드는 평가 저장소의 시작 상태를 확인한다. 모델은 돌리지 않는다."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EVALS = ROOT / "evals" / "superglossary"
GLOSSARY_SKILL = ROOT / "plugins" / "superglossary" / "skills" / "glossary" / "SKILL.md"
POINTER = re.compile(r"^\s*- 용어 사전: docs/superglossary/glossary\.md .*$", re.M)


class Prepare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory(dir="/tmp")
        cls.addClassCleanup(folder.cleanup)
        cls.run_root = Path(folder.name, "run")
        subprocess.run([sys.executable, str(EVALS / "prepare.py"), str(cls.run_root)],
                       check=True, capture_output=True)

    def read(self, path):
        return (self.run_root / path).read_text(encoding="utf-8")

    def test_pointer_comes_from_the_package(self):
        pointer = POINTER.search(GLOSSARY_SKILL.read_text(encoding="utf-8")).group(0).strip()
        for name in ("07-registration", "10-before-showing"):
            with self.subTest(fixture=name):
                self.assertIn(pointer, self.read(f"{name}/AGENTS.md"))
        self.assertEqual(list(self.run_root.rglob("AGENTS.template.md")), [])

    def test_cleanup_starts_from_an_old_pointer(self):
        self.assertIn("/superglossary:glossary로 추가한다", self.read("11-cleanup/AGENTS.md"))

    def test_plan_document_is_the_only_change(self):
        status = subprocess.run(
            ["git", "-C", str(self.run_root / "09-plan-names"), "status", "--porcelain", "-uall"],
            check=True, capture_output=True, text=True).stdout
        self.assertEqual(status, "?? docs/plans/2026-07-08-coupon-expiry.md\n")

    def test_large_glossary_is_over_300_terms(self):
        rows = [line for line in self.read("12-over-300/docs/superglossary/glossary.md").splitlines()
                if line.startswith("| ")]
        self.assertGreater(len(rows) - 2, 300)

    def test_follow_up_messages_are_not_visible_to_the_agent(self):
        for name in ("REPLY.md", "NOARG.md"):
            self.assertEqual(list(self.run_root.rglob(name)), [])


if __name__ == "__main__":
    unittest.main()
