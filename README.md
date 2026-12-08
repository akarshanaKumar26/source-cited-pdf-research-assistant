# Source-Cited PDF Research Assistant

A locally runnable research assistant for text-based PDF documents that answers user questions with explicit source citations (PDF filename, 1-based PDF page number, and supporting excerpt) without relying on paid APIs or cloud services.

> **Current Implementation Status: Initial Setup Stage**
>
> This repository currently contains the starter project structure, documentation, agreed backend–frontend interface stubs (`src/backend.py`), and a Streamlit starter interface (`app.py`) wired to a mock backend (`ui/mock_backend.py`) that returns deterministic placeholder responses. The real PDF extraction, chunking, embedding, vector retrieval, local LLM generation, and evidence-verification modules are **not implemented yet** (`src/backend.py` raises `NotImplementedError`).

---

## Project Objectives

- **Local-first document QA:** Build an end-to-end question-answering assistant for text-based PDFs that runs locally using open-source tools and local models.
- **Explicit source traceability:** Ground every generated answer in retrieved passages and display the source PDF filename, 1-based PDF page number, and supporting excerpt.
- **Evidence verification research:** Investigate whether adding a post-generation evidence-verification stage reduces unsupported claims in generated answers, and measure its impact on answer coverage and response latency. This is a planned research experiment, not a verified result.

---

## System Architecture

```mermaid
flowchart TD
    subgraph UI["1. User Interface (Streamlit)"]
        direction LR
        Upload["Upload One or More PDFs"]
        Ask["Ask a Question"]
        Display["View Answer, Filename, PDF Page & Excerpt"]
    end

    subgraph Ingestion["2. Document Ingestion Pipeline"]
        Extract["Extract Text Page by Page (PyMuPDF)"]
        CleanChunk["Clean & Split Text into Chunks"]
        Metadata["Attach Document & 1-Based Page Metadata"]
        EmbedDoc["Generate Embeddings (all-MiniLM-L6-v2)"]
        MetaStore[("Local PDFs & Chunk Metadata")]
        VectorStore[("Local Vector Search Index")]

        Extract --> CleanChunk --> Metadata
        Metadata --> EmbedDoc --> VectorStore
        Metadata --> MetaStore
    end

    subgraph QA["3. Question Answering Pipeline"]
        EmbedQ["Process & Embed User Question"]
        Retrieve["Retrieve Relevant Passages"]
        Prompt["Build Grounded Prompt with Citation IDs"]
        Generate["Generate Answer (Qwen3 via Ollama)"]
        Verify["Verify Claims Against Cited Passages (Planned)"]
        Decision{"Evidence Sufficient?"}
        Supported["Supported Answer"]
        PartialOrInsuff["Partially Supported or Insufficient-Evidence Outcome"]

        EmbedQ --> Retrieve --> Prompt --> Generate --> Verify --> Decision
        Decision -- "Yes" --> Supported
        Decision -- "Partial / No" --> PartialOrInsuff
    end

    Upload --> Extract
    Ask --> EmbedQ
    VectorStore --> Retrieve
    MetaStore --> Retrieve
    Supported --> Display
    PartialOrInsuff --> Display
```

*Figure 1: Planned system architecture showing the User Interface, Document Ingestion pipeline, and Question Answering pipeline with evidence verification.*

The planned architecture is organized into three connected layers:

1. **User Interface (`app.py`, `ui/`):**
   - **PDF Upload:** Users upload one or more text-based PDF files.
   - **Question Input:** Users submit natural-language questions about the uploaded documents.
   - **Answer & Source Display:** Displays the generated answer alongside each cited source's filename, 1-based PDF page number, and supporting excerpt, as well as the verification outcome.
2. **Document Ingestion Pipeline (`src/`):**
   - **Page-wise Text Extraction:** Extracts text from each uploaded PDF page by page while preserving page boundaries.
   - **Text Cleaning & Chunking:** Cleans extracted text and splits it into searchable passages.
   - **Document & Page Metadata:** Attaches source filename, 1-based PDF page number, and chunk identifiers to every chunk, storing original PDFs and chunk metadata locally.
   - **Embedding Generation & Local Vector Storage:** Generates dense vector embeddings for each chunk (`all-MiniLM-L6-v2`) and stores them in a local search index for similarity retrieval.
3. **Question Answering Pipeline (`src/`):**
   - **User Question Processing:** Cleans and embeds the user's question into the same vector space.
   - **Passage Retrieval:** Queries the local vector index and metadata store to retrieve the most relevant passages.
   - **Grounded Answer Generation:** Builds a prompt containing the retrieved passages labeled with citation IDs and generates an answer using a local LLM (`Qwen3` via Ollama) that references those citation IDs.
   - **Evidence Verification (Planned Research Component):** Checks generated claims against the cited passages to determine whether evidence is sufficient, producing **supported**, **partially supported**, or **insufficient-evidence** outcomes before rendering the final result.

---

## Pipeline Overview

### Document Ingestion Pipeline
When PDFs are uploaded and indexed, the ingestion pipeline extracts text page by page, cleans and splits the text into chunks, and attaches document and 1-based page metadata to each chunk. Each chunk is then converted into a local embedding vector and stored in the local search index alongside the persisted document and chunk metadata.

### Question-Answering Pipeline
When a question is submitted, it is embedded and matched against the local search index to retrieve relevant passages and their metadata. The retrieved passages are formatted with explicit citation IDs into a grounded prompt for the local language model. In the planned verification stage, the generated claims are checked against the cited passages so the interface can present supported answers, partially supported answers, or insufficient-evidence notices together with the filename, 1-based PDF page number, and excerpt.

---

## Planned Technologies

All planned components are designed to run locally without paid APIs:

| Component | Planned Technology | Role |
| :--- | :--- | :--- |
| Language | Python | Core application and pipeline implementation |
| User Interface | Streamlit | Web interface for PDF upload, questions, and source display |
| PDF Extraction | PyMuPDF | Page-by-page text extraction from text-based PDFs |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` | Local dense vector embeddings for chunks and questions |
| Vector Index | FAISS (if practical on target environment) | Local similarity search over chunk embeddings |
| Local LLM | Ollama (`qwen3:4b`, fallback `qwen3:1.7b`) | Local answer generation from retrieved passages |
| Metadata Storage | SQLite or JSON | Local persistence for document and chunk metadata |

---

## Local Setup Instructions

### 1. Prerequisites
- **Git** (e.g., [Git for Windows](https://git-scm.com/download/win))
- **Python 3.10+** ([Python downloads](https://www.python.org/downloads/windows/); on Windows, select **"Add python.exe to PATH"** during installation)

### 2. Clone the Repository
```powershell
git clone https://github.com/akarshanaKumar26/source-cited-pdf-research-assistant.git
cd source-cited-pdf-research-assistant
```

### 3. Create and Activate a Virtual Environment
In PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution with an `ExecutionPolicy` error, use one of these alternatives:
- Allow activation for the current PowerShell session only:
  ```powershell
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
  .\.venv\Scripts\Activate.ps1
  ```
- Or activate using Command Prompt (`cmd.exe`):
  ```cmd
  .venv\Scripts\activate.bat
  ```

### 4. Install Dependencies
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> **Note:** Currently `requirements.txt` only enables lightweight starter dependencies (`streamlit` and `pytest`) so contributors can run the starter UI and tests. Planned backend and AI dependencies (`pymupdf`, `sentence-transformers`, `faiss-cpu`, `ollama`) are commented out in `requirements.txt` and will be enabled as those modules are implemented.

### 5. Optional Local LLM Setup (Ollama)
Once the backend generation module is ready for local LLM testing:
1. Install Ollama from [ollama.com/download](https://ollama.com/download).
2. Pull and test the primary candidate model (requires internet access and local disk space for the initial download):
   ```powershell
   ollama run qwen3:4b
   ```
3. If a smaller model is needed for available memory or speed, test the fallback model:
   ```powershell
   ollama run qwen3:1.7b
   ```
4. Check active models and processor usage:
   ```powershell
   ollama ps
   ```

### 6. Run the Starter Application & Tests
Launch the Streamlit starter UI (currently powered by `ui/mock_backend.py`):
```powershell
streamlit run app.py
```

Run the existing test suite:
```powershell
pytest
```

---

## Current Limitations

- **Mock backend only:** `app.py` currently calls `ui/mock_backend.py`, which returns static placeholder responses rather than processing uploaded PDFs.
- **Unimplemented backend pipeline:** `src/backend.py` raises `NotImplementedError`, and the modules under `src/` are stubs/placeholders.
- **No verification or evaluation results yet:** Evidence verification, real retrieval, and evaluation metrics have not been implemented or measured.
- **Text-based PDFs only (planned):** OCR for scanned or image-only PDFs is outside the planned scope.

---

## Contributing

See [CONTRIBUTE.md](CONTRIBUTE.md) for team role assignments, module ownership, the agreed backend–frontend interface contract, and the Git branch workflow.
