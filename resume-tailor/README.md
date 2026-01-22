# Resume Tailor - AI-Powered Job Application Assistant

A multi-agent system built with CrewAI that automatically tailors resumes and prepares interview materials for specific job postings.

![CrewAI](https://img.shields.io/badge/CrewAI-Multi--Agent-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Python](https://img.shields.io/badge/Python-3.9+-yellow)

## 🚀 Features

- **Job Researcher Agent**: Analyzes job postings to extract key requirements
- **Personal Profiler Agent**: Creates comprehensive candidate profiles from GitHub and personal info
- **Resume Strategist Agent**: Tailors resumes to highlight relevant skills and experiences
- **Interview Preparer Agent**: Generates interview questions and talking points

## 🛠️ Installation

1. **Clone or navigate to the project directory:**

   ```bash
   cd resume-tailor
   ```

2. **Create a virtual environment:**

   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On Mac/Linux
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API keys:**

   ```bash
   copy .env.example .env
   # Edit .env and add your API keys
   ```

   You'll need:
   - **OpenAI API Key**: Get it from [OpenAI Platform](https://platform.openai.com/api-keys)
   - **Serper API Key**: Get it from [Serper.dev](https://serper.dev/)

## 🎯 Usage

### Option 1: Web Interface (Recommended)

1. **Start the server:**

   ```bash
   python server.py
   ```

2. **Open your browser** and navigate to `http://localhost:8000`

3. **Fill in the form:**
   - Job posting URL
   - Your GitHub profile URL
   - A personal write-up about your experience
   - Optionally upload your current resume

4. **Click "Tailor My Resume"** and watch the AI agents work!

### Option 2: Command Line

```python
from crew import ResumeTailorCrew

crew = ResumeTailorCrew(resume_path="./fake_resume.md")

result = crew.run(
    job_posting_url="https://example.com/job",
    github_url="https://github.com/yourusername",
    personal_writeup="Your professional summary..."
)

print(result['tailored_resume'])
print(result['interview_materials'])
```

## 📁 Project Structure

```
resume-tailor/
├── crew.py              # CrewAI multi-agent system
├── server.py            # FastAPI backend server
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── fake_resume.md       # Sample resume for testing
├── static/
│   └── index.html       # Modern web frontend
└── output/
    ├── tailored_resume.md
    └── interview_materials.md
```

## 🤖 How It Works

The system uses four specialized AI agents working together:

1. **Tech Job Researcher** 🔍
   - Scrapes and analyzes job postings
   - Extracts key skills, qualifications, and requirements
   - Uses web search to gather additional context

2. **Personal Profiler** 👤
   - Reviews your GitHub profile and contributions
   - Synthesizes your personal write-up
   - Creates a comprehensive professional profile

3. **Resume Strategist** 📝
   - Combines job requirements with your profile
   - Strategically updates each resume section
   - Highlights the most relevant experiences

4. **Interview Preparer** 🎤
   - Generates potential interview questions
   - Creates talking points based on your tailored resume
   - Helps you prepare for key discussion topics

## 🎓 Credits

This project is based on the **"Multi AI Agent Systems with crewAI"** course from [DeepLearning.AI](https://www.deeplearning.ai/), taught by João Moura, the creator of CrewAI.

## 📄 License

MIT License - feel free to use and modify for your own projects!
