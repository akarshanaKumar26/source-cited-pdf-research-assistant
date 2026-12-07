# Source-Cited PDF Research Assistant

A locally runnable research assistant for text-based PDF documents that aims to answer user questions with explicit source citations (PDF filename, 1-based PDF page number, and supporting excerpt) without relying on paid APIs or cloud services.

> **Project Status: Initial Setup Stage**
>
> This repository currently contains the starter project structure, documentation, agreed backend–frontend interface stubs, and a Streamlit starter UI connected to a mock backend (`ui/mock_backend.py`). The real PDF extraction, chunking, embedding, retrieval, local LLM generation, and evidence-verification modules are **not implemented yet**.

---

## Planned Workflow & Architecture

The planned pipeline follows these stages:

1. Upload one or more text-based PDFs.
2. Extract text page by page while preserving the filename and 1-based PDF page number.
3. Split text into chunks with document and page metadata attached.
4. Generate local embeddings for the chunks and store them in a local index.
5. Retrieve relevant passages for a user question.
6. Generate an answer from retrieved passages using a local language model.
7. Display the answer alongside the PDF filename, 1-based page number, and supporting excerpt.
8. *(Later stage)* Run an evidence-verification step to check whether answer claims are supported by the cited passages.

```text
+-------------+     +----------------+     +-------------+     +------------------+
|  PDF Files  | --> |  PDF Parser    | --> |   Chunker   | --> | Local Embeddings |
|  (User UI)  |     |  (PyMuPDF)     |     | (+ Page #)  |     | (all-MiniLM-L6)  |
+-------------+     +----------------+     +-------------+     +------------------+
                                                                         |
                                                                         v
+-------------+     +----------------+     +-------------+     +------------------+
|  Streamlit  | <-- |   Verifier     | <-- |  Local LLM  | <-- |  Vector Index &  |
|  UI Output  |     | (Planned Step) |     |  (Ollama)   |     |    Retriever     |
+-------------+     +----------------+     +-------------+     +------------------+
```

### Proposed Research Question

We plan to investigate whether adding an evidence-verification stage reduces unsupported claims in generated answers, and how it affects answer coverage and response time. This is a proposed experiment for our mini-project, not a proven result.

---

## Planned Technologies

All selected tools are free to run locally and do not require paid APIs:

| Component | Planned Technology | Role |
| :--- | :--- | :--- |
| Language | Python | Core implementation |
| User Interface | Streamlit | Web UI for PDF upload, questions, and citations |
| PDF Extraction | PyMuPDF | Page-by-page text extraction from text-based PDFs |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` | Local dense vector embeddings for chunks |
| Vector Index | FAISS (if practical on Windows) | Local similarity search over chunk embeddings |
| Local LLM | Ollama (`qwen3:4b`, fallback `qwen3:1.7b`) | Local answer generation from retrieved passages |
| Metadata Storage | SQLite or JSON | Local persistence for document and chunk metadata |

---

## Windows Setup Instructions (Both Team Members)

### 1. Prerequisites
- Install **Git for Windows**: https://git-scm.com/download/win
- Install **Python** (3.10+ recommended): https://www.python.org/downloads/windows/ (check **"Add python.exe to PATH"** during installation).

### 2. Clone the Repository
```powershell
git clone https://github.com/akarshanaKumar26/source-cited-pdf-research-assistant.git
cd source-cited-pdf-research-assistant
```

### 3. Create and Activate a Python Virtual Environment
In PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**If PowerShell blocks script execution** (with an `ExecutionPolicy` error), use one of these alternatives:
- Allow activation for the current PowerShell window only:
  ```powershell
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
  .\.venv\Scripts\Activate.ps1
  ```
- Or use Command Prompt (`cmd.exe`) instead:
  ```cmd
  .venv\Scripts\activate.bat
  ```
- Or run Python directly from the virtual environment without activating:
  ```powershell
  .\.venv\Scripts\python.exe -m pip install -r requirements.txt
  ```

### 4. Install Dependencies
Install the packages currently listed in `requirements.txt`:
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> **Note:** Right now `requirements.txt` only enables lightweight starter packages (`streamlit` and `pytest`) so both team members can run the starter UI and tests. Heavy AI/backend dependencies are commented out and will be enabled as those modules are implemented.

---

## Optional Ollama Setup (For Student 1's Laptop)

Student 1's Windows laptop (24 GB RAM, Intel i5, NVIDIA GeForce GTX 1650 with 4 GB VRAM) will run the local LLM experiments. Do not assume the model is pre-installed, fits completely in 4 GB VRAM, or uses GPU acceleration until tested on the machine.

1. Download and install Ollama for Windows from the official site:
   https://ollama.com/download/windows
2. Pull and test the primary candidate model (requires internet access and local disk space on the first download):
   ```powershell
   ollama run qwen3:4b
   ```
3. If `qwen3:4b` is too slow or exceeds available memory, test the smaller fallback model:
   ```powershell
   ollama run qwen3:1.7b
   ```
4. Check which model is loaded and whether it is running on CPU or GPU:
   ```powershell
   ollama ps
   ```

---

## Running the Starter Application

Once `requirements.txt` is installed in your virtual environment, you can launch the starter Streamlit UI (which currently uses `ui/mock_backend.py` and returns placeholder responses):

```powershell
streamlit run app.py
```

---

## Current Limitations

- **Mock backend only:** `app.py` currently calls `ui/mock_backend.py`, which returns static placeholder responses.
- **No real PDF processing yet:** `src/backend.py` raises `NotImplementedError`, and the modules under `src/` are stubs/placeholders.
- **No verification or benchmarks yet:** Evidence verification, real retrieval, and evaluation metrics have not been implemented or measured.
- **Text-based PDFs only (planned):** OCR for scanned PDFs is not part of the planned scope.

---

## Contributing & Branch Workflow

See [CONTRIBUTE.md](CONTRIBUTE.md) for file ownership, the agreed backend–frontend interface contract, and the Git branch/PR workflow.

---

*A complete system description, setup updates, and research experiment results will be added to this README as development progresses.*
