"""Multi-agent Crew for Customer Support (uses Gemini via environment variable)

Contains three agents:
 - support_agent: handles customer inquiry
 - qa_agent: reviews and improves the support reply
 - specialist_agent: handles escalations / complex technical follow-up

Expose: run_support(inputs: dict) -> dict
"""
from __future__ import annotations
import os
from typing import Any, Dict

# CrewAI imports (classroom has these installed)
from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Google Gemini LLM (gemini-2.5-flash)
gemini_llm = LLM(
    model=f"gemini/{os.getenv('GEMINI_MODEL_NAME', 'gemini-1.5-flash')}",
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Optional tools (only used if installed and configured)
try:
    from crewai_tools import SerperDevTool, ScrapeWebsiteTool
except Exception:
    SerperDevTool = None
    ScrapeWebsiteTool = None

# --- Agents -----------------------------------------------------------------
support_agent = Agent(
    role="Senior Support Representative",
    goal=(
        "Deliver the clearest, most complete and friendly answer to the customer's inquiry; "
        "do not make assumptions and cite sources when used."
    ),
    backstory=(
        "You work on the Customer Support team. You're empathetic, concise, and detail-oriented. "
        "When appropriate, ask clarifying questions before answering."
    ),
    allow_delegation=True,  # can delegate to specialist when needed
    verbose=False,
    llm=gemini_llm
)

support_quality_assurance_agent = Agent(
    role="Support Quality Assurance Specialist",
    goal=(
        "Ensure the support reply is accurate, complete and follows our tone guidance: friendly, helpful, "
        "and professional."
    ),
    backstory=(
        "You review support responses for accuracy and completeness. You suggest improvements, missing references, "
        "and tests or reproducible steps when appropriate."
    ),
    verbose=False,
    llm=gemini_llm
)

specialist_agent = Agent(
    role="Escalation / Specialist Engineer",
    goal=(
        "Handle complex technical follow-ups, produce diagnostics, and propose fixes or escalation paths."
    ),
    backstory=(
        "You are an engineer with deep product knowledge and access to internal debugging steps. "
        "If the issue requires code, provide minimal, safe reproducible examples and clear rollout guidance."
    ),
    allow_delegation=False,
    verbose=False,
    llm=gemini_llm
)

# --- Tools (best-effort: only attach if available) --------------------------
search_tool = SerperDevTool() if SerperDevTool is not None else None
scrape_tool = ScrapeWebsiteTool() if ScrapeWebsiteTool is not None else None

# --- Tasks ------------------------------------------------------------------
inquiry_resolution = Task(
    description=(
        "{customer} reached out with the following inquiry from {person}:\n\n{inquiry}\n\n"
        "Provide a complete, friendly, and well-sourced response. Ask clarifying questions only if required."
    ),
    expected_output=(
        "A customer-ready reply that answers the inquiry fully, includes steps, code snippets or links when relevant, "
        "and lists sources used."
    ),
    tools=[t for t in (scrape_tool, search_tool) if t is not None],
    agent=support_agent,
)

quality_assurance_review = Task(
    description=(
        "Review the draft support reply generated for {customer}. Verify facts, add missing references, suggest improvements, "
        "and produce the final message to send."
    ),
    expected_output=(
        "A polished, customer-ready message and a short QA checklist summarizing checks performed."
    ),
    agent=support_quality_assurance_agent,
)

escalation_task = Task(
    description=(
        "If the support reply needs deeper technical work, the Escalation Specialist should produce diagnostics, "
        "minimal repro, and recommended fixes or next steps."
    ),
    expected_output=(
        "Technical analysis, reproducible steps, suggested fixes, and a clear handoff note for engineering."
    ),
    agent=specialist_agent,
)

# --- Crew -------------------------------------------------------------------
crew = Crew(
    agents=[support_agent, support_quality_assurance_agent, specialist_agent],
    tasks=[inquiry_resolution, quality_assurance_review, escalation_task],
    memory=False,
    verbose=False,
)

# --- Runner -----------------------------------------------------------------

def run_support(inputs: Dict[str, Any]) -> Dict[str, Any]:
    """Run the support crew and return a JSON-serializable dict with results."""
    # Kickoff returns a CrewResult-like object; convert to dict for transport
    result = crew.kickoff(inputs=inputs)
    # result may already be serializable; ensure dict
    try:
        return result if isinstance(result, dict) else result.dict()
    except Exception:
        # best-effort serialization
        return {"raw": str(result)}


if __name__ == "__main__":
    example = {
        "customer": "DeepLearningAI",
        "person": "Andrew Ng",
        "inquiry": "How can I add memory to my crew and persist past conversations?"
    }
    out = run_support(example)
    import json

    print(json.dumps(out, indent=2))
