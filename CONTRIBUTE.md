# Contributing Guide & Collaboration Workflow

This document defines file ownership, the agreed backend–frontend contract, and the Git workflow for **Source-Cited PDF Research Assistant**.

---

## Team Roles & File Ownership

Assigning clear primary ownership reduces merge conflicts, though it does **not** guarantee zero conflicts—always communicate before editing shared files.

### Student 1 — Backend & AI Pipeline
**Primary files and directories:**
- `src/pdf_parser.py`
- `src/chunker.py`
- `src/embeddings.py`
- `src/vector_store.py`
- `src/retriever.py`
- `src/generator.py`
- `src/verifier.py`
- `src/citations.py`
- `src/storage.py`
- `src/backend.py`
- `tests/backend/`

**Responsibilities:**
- PDF text extraction and 1-based page metadata.
- Text chunking.
- Local embeddings and vector indexing.
- Passage retrieval.
- Ollama integration and prompt grounding.
- Answer and citation mapping.
- Later-stage evidence verification.
- Backend unit and integration tests.

### Student 2 — Frontend, Evaluation & Documentation
**Primary files and directories:**
- `app.py`
- `ui/`
- `evaluation/`
- `tests/ui/`
- `docs/review/`

**Responsibilities:**
- Streamlit layout and PDF upload UI.
- Question input, answer display, and source/citation rendering.
- Mock backend (`ui/mock_backend.py`) for independent UI development.
- Pilot evaluation questions and reference answers.
- Review presentation documentation.
- Frontend tests where useful.

### Shared Files (Coordinate Before Editing)
- `README.md`
- `CONTRIBUTE.md`
- `requirements.txt`
- `.gitignore`
- Any shared interface definitions (such as function signatures in `src/backend.py` and `ui/mock_backend.py`)

> **Rule for shared files:** Only one person should edit a shared file at a time, after coordinating with the other team member first.

---

## Agreed Backend–Frontend Contract

Both `src/backend.py` (real implementation, currently unimplemented stubs) and `ui/mock_backend.py` (mock for UI development) follow this interface:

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

We use two feature branches created from `main`:
- `backend-development` — **Student 1**
- `frontend-evaluation` — **Student 2**

### Daily / Feature Workflow
1. **Update your local `main` branch:**
   ```powershell
   git checkout main
   git pull origin main
   ```
2. **Switch to your working branch:**
   - Student 1: `git checkout backend-development`
   - Student 2: `git checkout frontend-evaluation`
   *(Optional: merge `main` into your branch if `main` has new commits: `git merge main`)*
3. **Make changes only in your assigned files** (coordinate before touching shared files).
4. **Commit and push to your own branch:**
   ```powershell
   git add <your-files>
   git commit -m "Describe your change clearly"
   git push origin <your-branch-name>
   ```
5. **Open a Pull Request (PR)** on GitHub from your branch into `main`.
6. **Discuss any shared-file changes** before merging.
7. **Update your working branch after the PR is merged:**
   ```powershell
   git checkout main
   git pull origin main
   git checkout <your-branch-name>
   git merge main
   ```

---

## GitHub Repository Permissions & Branch Protection (`main`)

Our intended policy:
- **Student 1 (Repository Owner):** Can review/merge PRs and push directly to `main` if needed.
- **Student 2 (Collaborator):** Must open a Pull Request and receive the owner's approval before merging into `main`. Must **not** have administrator access.

> **Important:** GitHub rulesets are not automatically active until configured on GitHub. If `main` is not yet protected, the repository owner should configure it in the GitHub web UI:

1. Go to the repository on GitHub: **Settings** → **Rules** → **Rulesets** → **New ruleset** → **New branch ruleset**.
2. Name the ruleset (e.g., `Protect main`) and set **Enforcement status** to **Active**.
3. Under **Bypass list**, add **Repository admin** (so the owner can bypass when needed; ensure Student 2 has **Write** role only, not **Admin**).
4. Under **Target branches**, add target **Include default branch** (or pattern `main`).
5. Under **Branch rules**, enable **Require a pull request before merging** and set **Required approvals** to **1**.
6. Click **Create**.
