"""
FastAPI Server for Resume Tailor Application
Provides REST API endpoints for the CrewAI multi-agent system
"""

import os
import asyncio
from typing import Optional
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel
import uvicorn
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Resume Tailor API",
    description="AI-powered resume tailoring using CrewAI multi-agent system",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class JobApplicationRequest(BaseModel):
    job_posting_url: str
    github_url: str
    personal_writeup: str
    resume_content: Optional[str] = None

class JobApplicationResponse(BaseModel):
    success: bool
    tailored_resume: str
    interview_materials: str
    message: str

class HealthResponse(BaseModel):
    status: str
    message: str

# Global variable to track processing status
processing_status = {
    "is_processing": False,
    "current_step": "",
    "progress": 0
}

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the main frontend page."""
    return FileResponse("static/index.html")

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    # Check if API keys are configured
    openai_key = os.getenv("OPENAI_API_KEY", "")
    serper_key = os.getenv("SERPER_API_KEY", "")
    
    if not openai_key or openai_key == "your_openai_api_key_here":
        return HealthResponse(
            status="warning",
            message="OpenAI API key not configured. Please set OPENAI_API_KEY in .env file."
        )
    
    if not serper_key or serper_key == "your_serper_api_key_here":
        return HealthResponse(
            status="warning", 
            message="Serper API key not configured. Please set SERPER_API_KEY in .env file."
        )
    
    return HealthResponse(status="healthy", message="All systems operational")

@app.get("/status")
async def get_status():
    """Get current processing status."""
    return processing_status

@app.post("/tailor", response_model=JobApplicationResponse)
async def tailor_resume(request: JobApplicationRequest):
    """
    Main endpoint to tailor a resume for a specific job posting.
    
    This runs the CrewAI multi-agent system which:
    1. Researches the job posting
    2. Profiles the candidate
    3. Tailors the resume
    4. Prepares interview materials
    """
    global processing_status
    
    if processing_status["is_processing"]:
        raise HTTPException(
            status_code=429,
            detail="Another request is being processed. Please wait."
        )
    
    try:
        processing_status["is_processing"] = True
        processing_status["current_step"] = "Initializing agents..."
        processing_status["progress"] = 10
        
        # Import crew here to avoid loading issues if API keys aren't set
        from crew import ResumeTailorCrew
        
        # If custom resume content provided, save it
        if request.resume_content:
            os.makedirs("output", exist_ok=True)
            with open("custom_resume.md", "w") as f:
                f.write(request.resume_content)
            crew = ResumeTailorCrew(resume_path="./custom_resume.md")
        else:
            crew = ResumeTailorCrew(resume_path="./fake_resume.md")
        
        processing_status["current_step"] = "Running AI agents..."
        processing_status["progress"] = 30
        
        # Run the crew (this takes a while)
        result = crew.run(
            job_posting_url=request.job_posting_url,
            github_url=request.github_url,
            personal_writeup=request.personal_writeup
        )
        
        processing_status["current_step"] = "Complete!"
        processing_status["progress"] = 100
        
        return JobApplicationResponse(
            success=True,
            tailored_resume=result["tailored_resume"],
            interview_materials=result["interview_materials"],
            message="Resume tailored successfully!"
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing request: {str(e)}"
        )
    finally:
        processing_status["is_processing"] = False
        processing_status["current_step"] = ""
        processing_status["progress"] = 0

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    """Upload a custom resume file."""
    try:
        content = await file.read()
        content_str = content.decode("utf-8")
        
        # Save to file
        with open("custom_resume.md", "w") as f:
            f.write(content_str)
        
        return {"success": True, "message": "Resume uploaded successfully", "content": content_str}
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error uploading file: {str(e)}"
        )

# Mount static files directory
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 Resume Tailor API Server")
    print("="*60)
    print("\nStarting server at http://localhost:8000")
    print("API Documentation at http://localhost:8000/docs")
    print("\nMake sure to configure your .env file with:")
    print("  - OPENAI_API_KEY")
    print("  - SERPER_API_KEY")
    print("="*60 + "\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
