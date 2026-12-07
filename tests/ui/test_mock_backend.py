"""Lightweight contract tests for the mock backend and backend stubs."""

import unittest

from src import backend
from ui import mock_backend


class MockBackendContractTests(unittest.TestCase):
    def test_index_documents_ok(self) -> None:
        result = mock_backend.index_documents(["docs/sample.pdf"])
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["indexed_files"], ["sample.pdf"])

    def test_index_documents_empty_returns_error(self) -> None:
        result = mock_backend.index_documents([])
        self.assertEqual(result["status"], "error")
        self.assertIn("error", result)

    def test_answer_question_ok_has_one_based_page_and_not_checked_status(self) -> None:
        result = mock_backend.answer_question("What dataset was used?")
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["verification_status"], "not_checked")
        self.assertGreaterEqual(len(result["sources"]), 1)
        self.assertGreaterEqual(result["sources"][0]["pdf_page"], 1)

    def test_answer_question_blank_returns_error(self) -> None:
        result = mock_backend.answer_question("   ")
        self.assertEqual(result["status"], "error")
        self.assertIn("error", result)

    def test_real_backend_stubs_raise_not_implemented(self) -> None:
        with self.assertRaises(NotImplementedError):
            backend.index_documents(["paper.pdf"])
        with self.assertRaises(NotImplementedError):
            backend.answer_question("What dataset was used?")


if __name__ == "__main__":
    unittest.main()
