# 🤖 Agentic Workflows

A collection of multi-agent AI systems built with CrewAI, featuring modern web interfaces and real-world applications.

## 📁 Projects

### 📝 Article Agents (`article-agents/`)

Multi-agent article writing system that creates high-quality content through collaborative AI agents.

**Features:**

- **Content Planner**: Researches and outlines topics
- **Content Writer**: Produces engaging articles
- **Editor**: Reviews and improves content quality
- Modern web interface with real-time progress
- Uses Google Gemini API

### 🎧 Customer Support Agents (`customer-support-agents/`)

Intelligent customer support system with three specialized agents working together.

**Features:**

- **Senior Support Representative**: Handles initial customer inquiries
- **Support Quality Assurance**: Reviews and improves responses
- **Escalation Engineer**: Manages complex technical issues
- Cooperative agent workflow with delegation
- Modern glassmorphism UI
- Uses Google Gemini API

### 📄 Resume Tailor (`resume-tailor/`)

AI-powered resume optimization and interview preparation system.

**Features:**

- **Resume Tailor**: Customizes resumes for specific job applications
- **Interview Prep**: Generates relevant interview questions and answers
- Web search integration for industry insights
- LinkedIn post generation
- Uses OpenAI API with Serper.dev integration

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- API keys for your preferred LLM provider

### Setup Each Project

1. **Clone the repository:**

   ```bash
   git clone https://github.com/LaurentJoel/Agents.git
   cd Agents
   ```

2. **Choose a project and navigate to it:**

   ```bash
   cd article-agents  # or customer-support-agents or resume-tailor
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**

   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

5. **Run the application:**

   ```bash
   python -m uvicorn server:app --reload
   ```

6. **Open your browser:**
   Navigate to `http://localhost:8000`

## 🔧 API Keys Required

### For Article Agents & Customer Support Agents:

- **Google Gemini API Key**: Get yours at [Google AI Studio](https://aistudio.google.com/apikey)

### For Resume Tailor:

- **OpenAI API Key**: Get yours at [OpenAI Platform](https://platform.openai.com/api-keys)
- **Serper API Key**: Get yours at [Serper.dev](https://serper.dev/)

## 🏗️ Architecture

Each project follows a similar architecture:

- **Backend**: FastAPI server with async endpoints
- **AI Agents**: CrewAI-powered multi-agent systems
- **Frontend**: Modern HTML/CSS/JavaScript interfaces
- **Environment**: Configurable via `.env` files

## 📚 Project Structure

```
Agents/
├── article-agents/
│   ├── crew.py          # Agent definitions and workflows
│   ├── server.py        # FastAPI backend
│   ├── static/
│   │   └── index.html   # Web interface
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── customer-support-agents/
│   ├── crew.py
│   ├── server.py
│   ├── static/index.html
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── resume-tailor/
│   ├── crew.py
│   ├── server.py
│   ├── static/index.html
│   ├── requirements.txt
│   ├── .env.example
│   ├── fake_resume.md
│   ├── output/
│   └── README.md
├── .gitignore
└── README.md
```

## 🎯 Use Cases

- **Content Creation**: Automated article writing with quality assurance
- **Customer Service**: Intelligent support ticket handling and escalation
- **Career Development**: Personalized resume optimization and interview prep

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source. Please check individual project folders for specific licensing.

## 🙏 Acknowledgments

- Built with [CrewAI](https://www.crewai.com/)
- Powered by [Google Gemini](https://ai.google.dev/) and [OpenAI](https://openai.com/)
- Web interfaces use modern CSS and JavaScript

---

**Happy building with AI agents! 🚀**
