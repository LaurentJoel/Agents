# Multi-Agent Article Writer (CrewAI Example)

This project demonstrates a multi-agent workflow using CrewAI to research, write, and edit a high-quality article on any topic.

## Features

- 3 specialized agents: Planner, Writer, Editor
- Each agent has a clear role, goal, and backstory
- Modern, intuitive frontend (no frameworks)
- FastAPI backend for easy API integration

## How it works

1. **Planner** researches the topic and creates an outline
2. **Writer** drafts the article based on the plan
3. **Editor** polishes the article for style and clarity

## Usage

1. Add your OpenAI API key to `.env`
2. Start the FastAPI server: `python server.py`
3. Open your browser to `http://localhost:8000`
4. Enter a topic and generate your article!

## Requirements

- Python 3.9+
- crewai>=0.86.0
- fastapi, uvicorn, python-dotenv

## Credits

- Built with [CrewAI](https://crewai.com)
- Inspired by DeepLearning.AI's Multi-Agent Systems course
