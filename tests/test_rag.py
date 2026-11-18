import os
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("OPENAI_API_KEY", "test-key")
os.environ.setdefault("TAVILY_API_KEY", "test-key")

from rag import read_file_text


class DocumentReadingTests(unittest.TestCase):
    def test_reads_text_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.txt"
            file_path.write_text("Nexora test document", encoding="utf-8")

            self.assertEqual(read_file_text(str(file_path)), "Nexora test document")

    def test_reads_python_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.py"
            file_path.write_text("print('hello')", encoding="utf-8")

            self.assertEqual(read_file_text(str(file_path)), "print('hello')")

    def test_rejects_unsupported_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.json"
            file_path.write_text("{}", encoding="utf-8")

            with self.assertRaises(ValueError):
                read_file_text(str(file_path))


if __name__ == "__main__":
    unittest.main()
