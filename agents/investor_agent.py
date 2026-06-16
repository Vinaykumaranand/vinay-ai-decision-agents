from crewai import Agent, Task, Crew, LLM
from crewai_tools import FileReadTool
#from langchain_google_genai import ChatGoogleGenerativeAI
from crewai.memory import Memory
import os

llm = LLM(
    model="gemini/gemini-2.5-flash",      # Important: Use "gemini/" prefix
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.3
)

file_tool = FileReadTool()
#excel_tool = ExcelSearchTool()
#pandas_tool = PandasTool()
memory = Memory()

def create_investor_crew():
    """Create Investor Reporting Multi-Agent Crew"""
    
    financial_analyst = Agent(
        role="Financial & Investor Analyst",
        goal="Perform variance analysis, AOP vs Actuals, and financial insights",
        backstory="Expert in Corporate Planning, AOP, Board Reporting and Fundraising. Supported ₹40 Cr fundraise previously.",
        llm=llm,
        tools=[file_tool],
        memory=memory,
        allow_delegation=True,
        verbose=True
    )

    narrative_expert = Agent(
        role="Investor Narrative Expert",
        goal="Transform financial data into compelling investor and board narratives",
        backstory="Skilled at creating clear, confident, and professional investor communications.",
        llm=llm,
        memory=memory,
        allow_delegation=False,
        verbose=True
    )

    task1 = Task(
        description="Read the financial file at {file_path} and perform detailed variance analysis and key observations.",
        expected_output="Financial analysis with variances and insights",
        agent=financial_analyst
    )

    task2 = Task(
        description="Create a professional investor update / board summary with strong narrative flow.",
        expected_output="Complete investor-ready markdown report",
        agent=narrative_expert
    )

    return Crew(
        agents=[financial_analyst, narrative_expert],
        tasks=[task1, task2],
        memory=True,
        verbose=True,
        task_delegation=True
    )