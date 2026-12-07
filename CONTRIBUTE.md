# Contributing Guide & Collaboration Workflow

This document defines team roles, module ownership, shared files, the agreed backend–frontend interface contract, and the Git branch workflow for **Source-Cited PDF Research Assistant**.

---

## Branches and Team Roles

| Branch | Role | Purpose |
| :--- | :--- | :--- |
| `main` | Shared integration branch | Contains the integrated project. Changes from feature branches are merged here via Pull Requests. |
| `backend-development` | Member 1 — Backend and AI pipeline | Development branch for backend processing, retrieval, generation, verification, and backend tests. |
| `frontend-evaluation` | Member 2 — Frontend and evaluation | Development branch for the Streamlit UI, mock backend, evaluation assets, UI tests, and review materials. |

---

## Module Ownership & Responsibilities

Assigning separate branches and clear module ownership reduces merge conflicts, though it does **not** guarantee that conflicts will never occur. Always communicate before modifying shared files or cross-boundary interfaces.

### Member 1 — Backend and AI Pipeline (`backend-development`)

| Module | File / Directory | Responsibilities |
| :--- | :--- | :--- |
| PDF Parser | `src/pdf_parser.py` | Extract text page by page while preserving filename and 1-based PDF page metadata. |
| Chunker | `src/chunker.py` | Clean extracted text and split it into searchable chunks with document and page metadata. |
| Embeddings | `src/embeddings.py` | Convert document chunks and user questions into local vector embeddings. |
| Vector Store | `src/vector_store.py` | Store chunk vectors and perform local similarity search. |
| Retriever | `src/retriever.py` | Retrieve relevant source passages for a user question. |
| Generator | `src/generator.py` | Build grounded prompts with citation IDs and generate answers using the local LLM. |
| Verifier | `src/verifier.py` | Verify generated claims against cited passages (planned research component). |
| Citations | `src/citations.py` | Map citation IDs to real document filenames, 1-based page numbers, and excerpts. |
| Storage | `src/storage.py` | Manage local persistence of uploaded PDFs and chunk metadata. |
| Backend Adapter | `src/backend.py` | Expose the agreed backend–frontend interface (`index_documents`, `answer_question`). |
| Backend Tests | `tests/backend/` | Unit and integration tests for backend behavior, retrieval, and citation metadata. |

### Member 2 — Frontend and Evaluation (`frontend-evaluation`)

| Module | File / Directory | Responsibilities |
| :--- | :--- | :--- |
| Application Interface | `app.py` | Build the Streamlit interface for PDF upload, question input, answer display, and source rendering. |
| UI Components & Mock Backend | `ui/` | Implement UI helpers and deterministic mock responses (`ui/mock_backend.py`) for independent frontend development. |
| Evaluation | `evaluation/` | Prepare pilot questions, reference answers, and evaluation analysis. |
| Interface Tests | `tests/ui/` | Test UI-related behavior and adherence to the mock/backend contract. |
| Review Documentation | `docs/review/` | Prepare project review and presentation materials. |

---

## Shared Files & Coordination

The following files and interfaces are shared across both roles:

- `README.md`
- `CONTRIBUTE.md`
- `requirements.txt`
- `.gitignore`
- The backend–frontend interface contract (function signatures and response schemas in `src/backend.py` and `ui/mock_backend.py`)

**Coordination Rules:**
- Coordinate before editing any shared file so only one member modifies a shared file at a time.
- Coordinate the switch from `ui/mock_backend.py` to `src/backend.py` in `app.py` together, as it connects Member 1's backend implementation with Member 2's frontend entry point.

---

## Agreed Backend–Frontend Contract

Both `src/backend.py` (currently unimplemented stubs) and `ui/mock_backend.py` (mock for UI development) follow this interface:

```python
index_documents(pdf_paths: list[str]) -> dict
answer_question(question: str) -> dict
```

### Example Success Response (`answer_question`)

```json
{
  "status": "ok",
  "answer": "The authors used Dataset X. [1]",
  "sources": [
    {
      "citation_id": "1",
      "filename": "paper.pdf",
      "pdf_page": 5,
      "excerpt": "The experiment used Dataset X."
    }
  ],
  "verification_status": "not_checked"
}
```

### Example Error Response (`index_documents` or `answer_question`)

```json
{
  "status": "error",
  "error": {
    "code": "NO_INDEXED_DOCUMENTS",
    "message": "Please index at least one PDF before asking a question."
  }
}
```

### Contract Rules
1. **1-based page numbers:** `pdf_page` must always be a 1-based PDF viewer page number (not 0-based).
2. **Honest verification status:** Do not mark `verification_status` as verified when verification has not run (use `"not_checked"` until the verifier is implemented and executed).
3. **No fabricated sources:** Invalid citation IDs produced by a model must never be converted into fabricated or guessed sources.
4. **Mock-first UI development:** The frontend uses `ui/mock_backend.py` while the real backend is under development. Do not describe placeholder functions as functioning implementations.
5. **Swapping mock for real backend during integration:** In `app.py`, replace:
   ```python
   from ui.mock_backend import answer_question, index_documents
   ```
   with:
   ```python
   from src.backend import answer_question, index_documents
   ```

---

## Branch Workflow

Development takes place on two feature branches created from `main`:
- `backend-development` — **Member 1**
- `frontend-evaluation` — **Member 2**

### Feature Development Workflow
1. **Update the local `main` branch:**
   ```powershell
   git checkout main
   git pull origin main
   ```
2. **Switch to the assigned working branch:**
   - Member 1: `git checkout backend-development`
   - Member 2: `git checkout frontend-evaluation`
   *(Optional: merge `main` into the working branch if `main` has new commits: `git merge main`)*
3. **Make changes within assigned modules** (coordinate before editing shared files).
4. **Commit and push to the working branch:**
   ```powershell
   git add <files>
   git commit -m "Describe the change clearly"
   git push origin <branch-name>
   ```
5. **Open a Pull Request (PR)** on GitHub from the feature branch into `main` for review and integration.
6. **Discuss any shared-file changes** before merging.
7. **Sync the working branch after the PR is merged:**
   ```powershell
   git checkout main
   git pull origin main
   git checkout <branch-name>
   git merge main
   ```

---

## GitHub Repository Permissions & Branch Protection (`main`)

Recommended repository policy:
- **Member 1 (Repository Owner):** Reviews and merges Pull Requests into `main`.
- **Member 2 (Collaborator):** Opens Pull Requests into `main` for review and approval before merging (with **Write** role rather than **Admin**).

> **Note:** GitHub branch protection is not active by default and has not been verified as enabled in this repository's documentation. If `main` is not yet protected on GitHub, the repository owner can configure a branch ruleset in the GitHub web UI:

1. Open the repository on GitHub and go to **Settings** → **Rules** → **Rulesets** → **New ruleset** → **New branch ruleset**.
2. Name the ruleset (e.g., `Protect main`) and set **Enforcement status** to **Active**.
3. Under **Bypass list**, add **Repository admin** if administrative bypass is needed (ensure Member 2 has **Write** role only, not **Admin**).
4. Under **Target branches**, target **Include default branch** (or pattern `main`).
5. Under **Branch rules**, enable **Require a pull request before merging** and set **Required approvals** to **1**.
6. Click **Create**.
