import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "src" / "rag_shortcut.py"
SPEC = importlib.util.spec_from_file_location("rag_shortcut", MODULE_PATH)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "00_INDEX").mkdir()
        (self.root / "notes").mkdir()
        (self.root / "notes" / "sales.md").write_text("# Sales", encoding="utf-8")
        (self.root / "notes" / "client report.md").write_text("# Report", encoding="utf-8")
        self.map = self.root / "00_INDEX" / "recall-map.md"

    def tearDown(self):
        self.tmp.cleanup()

    def write_map(self, pages):
        self.map.write_text(
            "| Category | Description | Pages |\n|---|---|---|\n"
            f"| sales-email | Sales | {pages} |\n", encoding="utf-8"
        )

    def test_valid_selection(self):
        self.write_map("`notes/sales.md`")
        self.assertEqual(module.select_pages(self.root, "sales-email"), ["notes/sales.md"])

    def test_case_insensitive_category(self):
        self.write_map("notes/sales.md")
        self.assertEqual(module.select_pages(self.root, "SALES-EMAIL"), ["notes/sales.md"])

    def test_multiple_pages_and_spaces(self):
        self.write_map("notes/sales.md, `notes/client report.md`")
        self.assertEqual(len(module.select_pages(self.root, "sales-email")), 2)

    def test_unknown_category_rejected(self):
        self.write_map("notes/sales.md")
        with self.assertRaises(module.RetrievalError):
            module.select_pages(self.root, "unknown")

    def test_missing_map_rejected(self):
        self.write_map("notes/sales.md")
        self.map.unlink()
        with self.assertRaises(module.RetrievalError):
            module.select_pages(self.root, "sales-email")

    def test_traversal_rejected(self):
        outside = self.root.parent / f"{self.root.name}-outside.md"
        outside.write_text("private", encoding="utf-8")
        try:
            self.write_map(f"../{outside.name}")
            with self.assertRaises(module.RetrievalError):
                module.select_pages(self.root, "sales-email")
        finally:
            outside.unlink(missing_ok=True)

    def test_absolute_path_rejected(self):
        self.write_map(str(self.root / "notes" / "sales.md"))
        with self.assertRaises(module.RetrievalError):
            module.select_pages(self.root, "sales-email")

    def test_missing_target_rejected(self):
        self.write_map("notes/missing.md")
        with self.assertRaises(module.RetrievalError):
            module.select_pages(self.root, "sales-email")

    def test_symlink_escape_rejected(self):
        outside = self.root.parent / f"{self.root.name}-symlink-outside.md"
        outside.write_text("private", encoding="utf-8")
        link = self.root / "notes" / "escape.md"
        try:
            link.symlink_to(outside)
            self.write_map("notes/escape.md")
            with self.assertRaises(module.RetrievalError):
                module.select_pages(self.root, "sales-email")
        finally:
            if link.is_symlink():
                link.unlink()
            outside.unlink(missing_ok=True)

    def test_empty_task_rejected(self):
        self.write_map("notes/sales.md")
        with self.assertRaises(module.RetrievalError):
            module.select_pages(self.root, "  ")


if __name__ == "__main__":
    unittest.main()
