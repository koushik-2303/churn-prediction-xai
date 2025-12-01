<!-- Copilot instructions for AI coding agents working on this repo -->
# Copilot instructions — churn-prediction-xai

Purpose
- Provide concise, actionable guidance so an AI coding assistant can be productive immediately in this repository.

Big picture (what to know first)
- Top-level layout: `src/` (source scripts), `data/` (datasets), `models/` (trained artifacts), `README.md`, and `requirements.txt`.
- Major components:
  - Data generation / preprocessing: `src/generate_synthetic_churn_data.py` (script-level entry).
  - Model training: `src/train_model.py` (produces artifacts under `models/`).
  - API service: `src/api/main.py` (serves predictions; may expose an ASGI `app`).
  - Dashboard: `src/dashboard/app.py` (visualization; likely communicates with the API).

Data & integration flow (inferred from structure)
- Expected flow: `src/generate_synthetic_churn_data.py` -> `src/train_model.py` -> outputs to `models/` -> `src/api/main.py` loads model(s) -> `src/dashboard/app.py` queries API for visualization.
- When editing code that reads/writes models or data, search for `models/` and `data/` paths (these are shared integration points).

Developer workflows and commands (explicit, safe suggestions)
- Create and activate a virtual environment, then install deps:
  - PowerShell:
    ```powershell
    python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
    ```
- Run scripts (conservative defaults — inspect the target file first):
  - Training / data scripts: `python src/train_model.py` or `python src/generate_synthetic_churn_data.py` (open file to confirm expected CLI args).
  - API: If `src/api/main.py` defines an ASGI `app`, run via Uvicorn: `uvicorn src.api.main:app --reload`.
  - Dashboard: `python src/dashboard/app.py` or run the front-end tool the file uses; inspect `app.py` for Flask/Streamlit/Plotly Dash entrypoints.

Repository-specific patterns & conventions
- Script-first style: many top-level behaviors live in small scripts under `src/`. Prefer editing those script files rather than adding unrelated CLI wrappers.
- Model artifacts: save/load location is `models/`. Keep artifact names stable (search for `.pkl`, `.joblib`, or `.sav` when implementing persistence).
- No tests present: there are currently no tests or CI files detected; prefer small, easily-reviewable changes and add unit tests alongside functional changes where practical.

What I found that the assistant must verify before making changes
- Several key files are empty or placeholders (`src/train_model.py`, `src/api/main.py`, `src/generate_synthetic_churn_data.py`, `src/dashboard/app.py`, `requirements.txt`) — inspect each file before modifying or running.
- Because implementations are missing, do not assume specific libraries (FastAPI, Flask, scikit-learn) — detect imports at the top of each file and decide the runtime/command accordingly.

Useful search patterns for the codebase
- Find model loads/saves: `grep -R "load\(|save\(|joblib|pickle" src/`
- Find web frameworks: `grep -R "FastAPI\|Flask\|streamlit\|dash\|uvicorn" src/`
- Find dataset paths: `grep -R "models/\|data/" -n src/`

Editing rules for the assistant (keep changes safe and discoverable)
- Before running or editing code, open the file and summarize (1–2 lines) what the file does and what imports it uses.
- If a file is empty, ask the user before scaffolding a full implementation.
- When adding model persistence, prefer explicit path constants near the top of the script (e.g., `MODEL_DIR = Path(__file__).resolve().parents[1] / "models"`) to avoid hard-coded relative paths.

When to ask the user
- If a script is empty or its intended behavior is ambiguous, ask for clarification before implementing.
- Confirm preferred model artifact format (pickle, joblib, ONNX) before adding persistence code.

Key files to inspect first (examples)
- `src/train_model.py` — training entrypoint and where model artifacts should be produced.
- `src/api/main.py` — API server; look for an exported `app` object or a `main()` entry.
- `src/dashboard/app.py` — dashboard startup and how it connects to the API.
- `requirements.txt` — dependencies; it is currently empty and should be updated when adding frameworks.

If any of this guidance looks incomplete or you want more automation (scaffolding run scripts, or adding CI), tell me which area to expand and I will update this file.
