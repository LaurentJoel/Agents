# Multi‑Agent Customer Support (demo)

This demo implements an L3 multi-agent customer support workflow (Support, QA, Specialist) and a modern frontend.

Quick start

1. Copy your existing Google API key into this folder's `.env` (or set `GOOGLE_API_KEY` in your environment). You can reuse the same key from your `resume-tailor` project.

   cp ../resume-tailor/.env ./.env # or manually copy the GOOGLE_API_KEY value

2. Install dependencies (use the classroom environment if available):

   pip install -r requirements.txt

3. Run the dev server:

   python -m uvicorn server:app --reload --port 3333

4. Open http://localhost:3333 in your browser.

Files

- `crew.py` — defines the three agents and `run_support` helper
- `server.py` — FastAPI app and `/support` endpoint
- `static/index.html` — modern, mobile-friendly UI

Notes

- The demo expects `GEMINI_MODEL_NAME` (defaults to `gemini-2.5-flash`) and `GOOGLE_API_KEY` to be set.
- If you want me to start the server for you, say "Start the support demo" and I'll run it in the workspace terminal.
