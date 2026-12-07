"""Streamlit starter interface for the Source-Cited PDF Research Assistant.

Owner: Student 2
Note: Currently wired to ui.mock_backend for UI development. Once the real
backend is ready, replace the import below with:
    from src.backend import answer_question, index_documents
"""

from __future__ import annotations

import streamlit as st

from ui.mock_backend import answer_question, index_documents

st.set_page_config(
    page_title="Source-Cited PDF Research Assistant",
    layout="wide",
)

st.title("Source-Cited PDF Research Assistant")
st.info(
    "Starter UI mode: currently connected to `ui/mock_backend.py` "
    "(placeholder responses only; real PDF indexing and local LLM generation are not implemented yet)."
)

with st.sidebar:
    st.header("1. Upload PDFs")
    uploaded_files = st.file_uploader(
        "Select one or more text-based PDFs",
        type=["pdf"],
        accept_multiple_files=True,
    )
    if st.button("Index Documents"):
        file_names = [f.name for f in uploaded_files] if uploaded_files else []
        index_result = index_documents(file_names)
        if index_result.get("status") == "ok":
            st.success(index_result.get("message", "Documents indexed."))
            st.write("Files:", index_result.get("indexed_files", []))
        else:
            error_info = index_result.get("error", {})
            st.error(
                f"{error_info.get('code', 'ERROR')}: "
                f"{error_info.get('message', 'Indexing failed.')}"
            )

st.header("2. Ask a Question")
question = st.text_input("Enter a question about your uploaded PDFs:")

if st.button("Get Source-Cited Answer"):
    response = answer_question(question)
    if response.get("status") == "ok":
        st.subheader("Answer")
        st.write(response.get("answer", ""))
        st.caption(f"Verification status: `{response.get('verification_status', 'not_checked')}`")

        st.subheader("Cited Sources")
        sources = response.get("sources", [])
        if not sources:
            st.write("No sources returned.")
        for src in sources:
            with st.expander(
                f"[{src.get('citation_id', '?')}] {src.get('filename', 'unknown')} "
                f"(Page {src.get('pdf_page', '?')})"
            ):
                st.write(src.get("excerpt", ""))
    else:
        error_info = response.get("error", {})
        st.error(
            f"{error_info.get('code', 'ERROR')}: "
            f"{error_info.get('message', 'Unable to answer question.')}"
        )
