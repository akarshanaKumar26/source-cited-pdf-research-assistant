"""Backend facade for the Source-Cited PDF Research Assistant.

Defines the agreed interface between the backend pipeline (Student 1)
and the Streamlit frontend (Student 2).

Note: These functions are currently unimplemented stubs.
"""

from __future__ import annotations

from typing import Any


def index_documents(pdf_paths: list[str]) -> dict[str, Any]:
    """Extract, chunk, embed, and index one or more text-based PDFs.

    Agreed success response shape:
        {
            "status": "ok",
            "indexed_files": ["paper.pdf"],
            "total_chunks": 42,
        }

    Agreed error response shape:
        {
            "status": "error",
            "error": {
                "code": "INDEXING_FAILED",
                "message": "Human-readable explanation."
            }
        }
    """
    raise NotImplementedError("Backend indexing pipeline is not implemented yet.")


def answer_question(question: str) -> dict[str, Any]:
    """Retrieve relevant PDF chunks and generate a source-cited answer.

    Agreed success response shape:
        {
            "status": "ok",
            "answer": "The authors used Dataset X. [1]",
            "sources": [
                {
                    "citation_id": "1",
                    "filename": "paper.pdf",
                    "pdf_page": 5,  # 1-based PDF viewer page number
                    "excerpt": "The experiment used Dataset X."
                }
            ],
            "verification_status": "not_checked"
        }

    Agreed error response shape:
        {
            "status": "error",
            "error": {
                "code": "NO_INDEXED_DOCUMENTS",
                "message": "Please index at least one PDF before asking a question."
            }
        }
    """
    raise NotImplementedError("Backend question-answering pipeline is not implemented yet.")
