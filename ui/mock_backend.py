"""Mock backend for UI development before the real RAG pipeline is ready.

Owner: Student 2
Note: This module returns deterministic placeholder responses that follow the
agreed backend-frontend contract. It does not parse PDFs, compute embeddings,
or run an LLM.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def index_documents(pdf_paths: list[str]) -> dict[str, Any]:
    """Simulate document indexing for frontend development."""
    if not pdf_paths:
        return {
            "status": "error",
            "error": {
                "code": "NO_FILES_PROVIDED",
                "message": "Please select at least one PDF file to index.",
            },
        }

    filenames = [Path(path).name for path in pdf_paths]
    return {
        "status": "ok",
        "indexed_files": filenames,
        "total_chunks": 0,
        "message": "Mock indexing complete (placeholder response; no real index created).",
    }


def answer_question(question: str) -> dict[str, Any]:
    """Return a sample source-cited answer following the agreed contract."""
    cleaned = question.strip()
    if not cleaned:
        return {
            "status": "error",
            "error": {
                "code": "EMPTY_QUESTION",
                "message": "Please enter a non-empty question.",
            },
        }

    return {
        "status": "ok",
        "answer": (
            "Mock response: The authors evaluated their approach using Dataset X. [1]"
        ),
        "sources": [
            {
                "citation_id": "1",
                "filename": "paper.pdf",
                "pdf_page": 5,
                "excerpt": "The experiment used Dataset X.",
            }
        ],
        "verification_status": "not_checked",
    }
