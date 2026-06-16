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

def create_telesales_crew():
    """Create Telesales Performance Multi-Agent Crew"""
    
    performance_analyst = Agent(
        role="Telesales Performance Analyst",
        goal="Analyze call logs, conversion rates, revenue and funnel efficiency",
        backstory="Expert in sales analytics and performance scoring.",
        llm=llm,
        tools=[file_tool],
        memory=memory,
        allow_delegation=True,
        verbose=True
    )

    sales_coach = Agent(
        role="Sales Performance Coach",
        goal="Provide specific, actionable coaching recommendations",
        backstory="Practical coach who gives data-backed insights to improve sales performance.",
        llm=llm,
        memory=memory,
        allow_delegation=False,
        verbose=True
    )

    task1 = Task(
        description="Read the telesales data at {file_path} and create performance scorecards and identify patterns.",
        expected_output="Detailed performance analysis and scorecards",
        agent=performance_analyst
    )

    task2 = Task(
        description="Based on the analysis, create specific coaching recommendations and action plan.",
        expected_output="Actionable coaching report",
        agent=sales_coach
    )

    return Crew(
        agents=[performance_analyst, sales_coach],
        tasks=[task1, task2],
        memory=True,
        verbose=True,
        task_delegation=True
    )