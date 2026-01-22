"""
FastAPI server for Multi-Agent Article Writer
"""
import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from crew import run_article_agents

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
def index():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/generate")
async def generate(request: Request):
    data = await request.json()
    topic = data.get("topic", "Artificial Intelligence")
    try:
        result = run_article_agents(topic)
        return {"success": True, "article": result}
    except Exception as e:
        return JSONResponse(status_code=500, content={"success": False, "error": str(e)})
