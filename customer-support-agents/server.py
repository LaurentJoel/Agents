"""FastAPI server for the Customer Support multi-agent demo.
Serves a small modern frontend and exposes /support to run the Crew.
"""
from __future__ import annotations
import os
import json
import asyncio
from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# load .env if present
env_path = Path(__file__).parent / ".env"
if env_path.exists():
    load_dotenv(env_path)

# prefer GEMINI model name from env
GEMINI_MODEL = os.environ.get("GEMINI_MODEL_NAME", "gemini-2.5-flash")

# local imports
from crew import run_support  # the crew runner in the same folder

app = FastAPI(title="Customer Support Agents (demo)")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

HERE = Path(__file__).parent


@app.get("/", response_class=HTMLResponse)
async def index():
    return FileResponse(HERE / "static" / "index.html")


@app.post("/support")
async def support_endpoint(req: Request):
    payload = await req.json()
    # minimal validation
    for k in ("customer", "person", "inquiry"):
        if k not in payload:
            raise HTTPException(status_code=400, detail=f"missing field: {k}")

    # run crew in a thread to avoid blocking
    try:
        result = await asyncio.to_thread(run_support, payload)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    # normalize response (prefer returning structured fields)
    response: Dict[str, Any] = {"success": True, "result": result}

    # provide a convenience `article` field (legacy/frontend compatibility)
    # - try to synthesize a customer-ready message from the QA task if present
    tasks = result.get("tasks_output") if isinstance(result, dict) else None
    if tasks and isinstance(tasks, list) and len(tasks) > 0:
        # try to find the QA final message (best-effort)
        qa = None
        for t in tasks:
            name = t.get("name", "").lower()
            if "quality" in name or "qa" in name:
                qa = t
                break
        final_text = None
        if qa:
            final_text = qa.get("raw") or qa.get("summary") or qa.get("output")
        else:
            # fallback to last task
            last = tasks[-1]
            final_text = last.get("raw") or last.get("output")

        response["article"] = {"raw": final_text, "tasks_output": tasks}
    else:
        # fallback: include full result under article.raw
        response["article"] = {"raw": result}

    return JSONResponse(response)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("server:app", host="127.0.0.1", port=3333, reload=True)
