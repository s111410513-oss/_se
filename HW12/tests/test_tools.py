import unittest
from tools import add_numbers, run_tool
from retrieval import search_knowledge


class ToolTests(unittest.TestCase):
    def test_add_numbers(self):
        self.assertEqual(add_numbers(12, 30), 42)

    def test_add_rejects_boolean(self):
        with self.assertRaises(ValueError):
            add_numbers(True, 2)

    def test_tool_allowlist(self):
        with self.assertRaises(ValueError):
            run_tool("unknown_tool", {})

    def test_knowledge_search(self):
        results = search_knowledge("大型語言模型")
        self.assertTrue(isinstance(results, list))


if __name__ == "__main__":
    unittest.main()
