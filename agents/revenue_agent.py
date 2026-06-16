from crewai import Agent, Task, Crew, LLM
#from crewai_tools import ExcelSearchTool
from crewai_tools import FileReadTool
#from langchain_google_genai import ChatGoogleGenerativeAI
from crewai.memory import Memory
import os

llm = LLM(
    model="gemini/gemini-2.0-flash",      # Important: Use "gemini/" prefix
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.3
)


file_tool = FileReadTool()
#pandas_tool = PandasTool()
memory = Memory()

def create_revenue_crew():
    """Create Revenue Analytics Multi-Agent Crew"""
    
    data_analyst = Agent(
        role="Senior Revenue & Growth Analyst",
        goal="Perform deep analysis on revenue, marketing, LTV, CAC, take-rate, and cohort data",
        backstory="Expert FP&A analyst with 12+ years in Gaming, SaaS, and Consumer Internet.",
        llm=llm,                          # Explicitly passed
        tools=[file_tool],
        memory=memory,
        allow_delegation=True,
        verbose=True
    )

    strategist = Agent(
        role="Revenue Strategy Lead",
        goal="Generate executive-level insights and actionable recommendations",
        backstory="Strategic leader who translates data into clear business recommendations.",
        llm=llm,
        memory=memory,
        allow_delegation=False,
        verbose=True
    )

    report_writer = Agent(
        role="Executive Report Writer",
        goal="Create professional, concise CEO-ready reports",
        backstory="Expert in turning complex analysis into clear executive communication.",
        llm=llm,
        memory=memory,
        verbose=True
    )

    task1 = Task(description="Read the file at {file_path} and perform detailed analysis...", 
                 expected_output="Comprehensive data analysis...", 
                 agent=data_analyst)

    task2 = Task(description="Based on the analysis, identify key insights and 5-8 actionable recommendations.", 
                 expected_output="Strategic insights...", 
                 agent=strategist)

    task3 = Task(description="Compile everything into a clean professional executive summary.", 
                 expected_output="Final polished CEO-ready markdown report", 
                 agent=report_writer)

    return Crew(
        agents=[data_analyst, strategist, report_writer],
        tasks=[task1, task2, task3],
        memory=True,
        verbose=True,
        task_delegation=True
    )