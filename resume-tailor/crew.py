"""
CrewAI Resume Tailor - Multi-Agent System for Job Applications
Based on DeepLearning.AI's course on Agentic Workflows
Updated for CrewAI 0.86.0+ compatibility
"""

import warnings
warnings.filterwarnings('ignore')

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import ScrapeWebsiteTool, FileReadTool, SerperDevTool

# Load environment variables
load_dotenv()

# Configure Google Gemini LLM (gemini-2.5-flash has available quota)
gemini_llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)

class ResumeTailorCrew:
    """
    A multi-agent system that tailors resumes for specific job postings.
    
    This crew consists of 4 specialized agents:
    1. Tech Job Researcher - Analyzes job postings
    2. Personal Profiler - Creates comprehensive candidate profiles
    3. Resume Strategist - Tailors resumes to match job requirements
    4. Interview Preparer - Creates interview prep materials
    """
    
    def __init__(self, resume_path: str = "./fake_resume.md"):
        """Initialize the crew with tools and agents."""
        self.resume_path = resume_path
        self._setup_tools()
        self._setup_agents()
        
    def _setup_tools(self):
        """Initialize all the tools needed by the agents."""
        self.search_tool = SerperDevTool()
        self.scrape_tool = ScrapeWebsiteTool()
        self.read_resume = FileReadTool(file_path=self.resume_path)
        
    def _setup_agents(self):
        """Create all the specialized agents."""
        
        # Agent 1: Researcher
        self.researcher = Agent(
            role="Tech Job Researcher",
            goal="Make sure to do amazing analysis on "
                 "job posting to help job applicants",
            tools=[self.scrape_tool, self.search_tool],
            llm=gemini_llm,
            verbose=True,
            backstory=(
                "As a Job Researcher, your prowess in "
                "navigating and extracting critical "
                "information from job postings is unmatched. "
                "Your skills help pinpoint the necessary "
                "qualifications and skills sought "
                "by employers, forming the foundation for "
                "effective application tailoring."
            )
        )
        
        # Agent 2: Profiler
        self.profiler = Agent(
            role="Personal Profiler for Engineers",
            goal="Do incredible research on job applicants "
                 "to help them stand out in the job market",
            tools=[self.scrape_tool, self.search_tool, self.read_resume],
            llm=gemini_llm,
            verbose=True,
            backstory=(
                "Equipped with analytical prowess, you dissect "
                "and synthesize information "
                "from diverse sources to craft comprehensive "
                "personal and professional profiles, laying the "
                "groundwork for personalized resume enhancements."
            )
        )
        
        # Agent 3: Resume Strategist
        self.resume_strategist = Agent(
            role="Resume Strategist for Engineers",
            goal="Find all the best ways to make a "
                 "resume stand out in the job market.",
            tools=[self.scrape_tool, self.search_tool, self.read_resume],
            llm=gemini_llm,
            verbose=True,
            backstory=(
                "With a strategic mind and an eye for detail, you "
                "excel at refining resumes to highlight the most "
                "relevant skills and experiences, ensuring they "
                "resonate perfectly with the job's requirements."
            )
        )
        
        # Agent 4: Interview Preparer
        self.interview_preparer = Agent(
            role="Engineering Interview Preparer",
            goal="Create interview questions and talking points "
                 "based on the resume and job requirements",
            tools=[self.scrape_tool, self.search_tool, self.read_resume],
            llm=gemini_llm,
            verbose=True,
            backstory=(
                "Your role is crucial in anticipating the dynamics of "
                "interviews. With your ability to formulate key questions "
                "and talking points, you prepare candidates for success, "
                "ensuring they can confidently address all aspects of the "
                "job they are applying for."
            )
        )
    
    def _create_tasks(self, job_posting_url: str, github_url: str, personal_writeup: str):
        """Create all the tasks for the crew."""
        
        # Task 1: Research job posting
        research_task = Task(
            description=(
                f"Analyze the job posting URL provided ({job_posting_url}) "
                "to extract key skills, experiences, and qualifications "
                "required. Use the tools to gather content and identify "
                "and categorize the requirements."
            ),
            expected_output=(
                "A structured list of job requirements, including necessary "
                "skills, qualifications, and experiences."
            ),
            agent=self.researcher
        )
        
        # Task 2: Profile the candidate
        profile_task = Task(
            description=(
                f"Compile a detailed personal and professional profile "
                f"using the GitHub ({github_url}) URLs, and personal write-up "
                f"({personal_writeup}). Utilize tools to extract and "
                "synthesize information from these sources."
            ),
            expected_output=(
                "A comprehensive profile document that includes skills, "
                "project experiences, contributions, interests, and "
                "communication style."
            ),
            agent=self.profiler
        )
        
        # Task 3: Tailor resume
        resume_strategy_task = Task(
            description=(
                "Using the profile and job requirements obtained from "
                "previous tasks, tailor the resume to highlight the most "
                "relevant areas. Employ tools to adjust and enhance the "
                "resume content. Make sure this is the best resume even but "
                "don't make up any information. Update every section, "
                "including the initial summary, work experience, skills, "
                "and education. All to better reflect the candidates "
                "abilities and how it matches the job posting."
            ),
            expected_output=(
                "An updated resume that effectively highlights the candidate's "
                "qualifications and experiences relevant to the job."
            ),
            output_file="output/tailored_resume.md",
            context=[research_task, profile_task],
            agent=self.resume_strategist
        )
        
        # Task 4: Interview prep
        interview_preparation_task = Task(
            description=(
                "Create a set of potential interview questions and talking "
                "points based on the tailored resume and job requirements. "
                "Utilize tools to generate relevant questions and discussion "
                "points. Make sure to use these question and talking points to "
                "help the candidate highlight the main points of the resume "
                "and how it matches the job posting."
            ),
            expected_output=(
                "A document containing key questions and talking points "
                "that the candidate should prepare for the initial interview."
            ),
            output_file="output/interview_materials.md",
            context=[research_task, profile_task, resume_strategy_task],
            agent=self.interview_preparer
        )
        
        return [research_task, profile_task, resume_strategy_task, interview_preparation_task]
    
    def run(self, job_posting_url: str, github_url: str, personal_writeup: str) -> dict:
        """
        Run the crew to tailor a resume for a specific job posting.
        
        Args:
            job_posting_url: URL of the job posting
            github_url: GitHub profile URL of the candidate
            personal_writeup: A personal description of the candidate
            
        Returns:
            dict: Contains the tailored resume and interview materials
        """
        # Create output directory if it doesn't exist
        os.makedirs("output", exist_ok=True)
        
        # Create tasks
        tasks = self._create_tasks(job_posting_url, github_url, personal_writeup)
        
        # Create the crew
        crew = Crew(
            agents=[
                self.researcher,
                self.profiler,
                self.resume_strategist,
                self.interview_preparer
            ],
            tasks=tasks,
            verbose=True
        )
        
        # Prepare inputs
        inputs = {
            'job_posting_url': job_posting_url,
            'github_url': github_url,
            'personal_writeup': personal_writeup
        }
        
        # Run the crew
        result = crew.kickoff(inputs=inputs)
        
        # Read the generated files
        tailored_resume = ""
        interview_materials = ""
        
        try:
            with open("output/tailored_resume.md", "r") as f:
                tailored_resume = f.read()
        except FileNotFoundError:
            tailored_resume = "Resume generation failed"
            
        try:
            with open("output/interview_materials.md", "r") as f:
                interview_materials = f.read()
        except FileNotFoundError:
            interview_materials = "Interview materials generation failed"
        
        return {
            "result": str(result),
            "tailored_resume": tailored_resume,
            "interview_materials": interview_materials
        }


# Example usage
if __name__ == "__main__":
    # Initialize the crew
    crew = ResumeTailorCrew(resume_path="./fake_resume.md")
    
    # Example job application inputs
    job_application_inputs = {
        'job_posting_url': 'https://jobs.lever.co/AIFund/6c82e23e-d954-4dd8-a734-c0c2c5ee00f1',
        'github_url': 'https://github.com/joaomdmoura',
        'personal_writeup': """Noah is an accomplished Software
        Engineering Leader with 18 years of experience, specializing in
        managing remote and in-office teams, and expert in multiple
        programming languages and frameworks. He holds an MBA and a strong
        background in AI and data science. Noah has successfully led
        major tech initiatives and startups, proving his ability to drive
        innovation and growth in the tech industry. Ideal for leadership
        roles that require a strategic and innovative approach."""
    }
    
    # Run the crew
    result = crew.run(
        job_posting_url=job_application_inputs['job_posting_url'],
        github_url=job_application_inputs['github_url'],
        personal_writeup=job_application_inputs['personal_writeup']
    )
    
    print("\n" + "="*50)
    print("TAILORED RESUME:")
    print("="*50)
    print(result['tailored_resume'])
    
    print("\n" + "="*50)
    print("INTERVIEW MATERIALS:")
    print("="*50)
    print(result['interview_materials'])
