import os
import unittest

os.environ.setdefault("OPENAI_API_KEY", "test-key")
os.environ.setdefault("TAVILY_API_KEY", "test-key")

from agent import DEFAULT_MODEL, normalize_model_name


class AgentModelTests(unittest.TestCase):
    def test_missing_model_uses_default(self):
        self.assertEqual(normalize_model_name(None), DEFAULT_MODEL)

    def test_unknown_model_uses_default(self):
        self.assertEqual(normalize_model_name("unknown-model"), DEFAULT_MODEL)

    def test_supported_model_is_preserved(self):
        self.assertEqual(normalize_model_name("gpt-4o-mini"), "gpt-4o-mini")


if __name__ == "__main__":
    unittest.main()
