import os
import unittest

os.environ.setdefault("OPENAI_API_KEY", "test-key")
os.environ.setdefault("TAVILY_API_KEY", "test-key")

from tools import calculator


class CalculatorTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculator.invoke({"expression": "2 + 2"}), "4")

    def test_math_square_root(self):
        self.assertEqual(calculator.invoke({"expression": "math.sqrt(16)"}), "4.0")

    def test_invalid_expression_returns_error(self):
        result = calculator.invoke({"expression": "open('/etc/passwd')"})
        self.assertTrue(result.startswith("Calculation error"))


if __name__ == "__main__":
    unittest.main()
