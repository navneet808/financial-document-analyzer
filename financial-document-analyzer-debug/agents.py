# ----------- IMPORTS -----------
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from tools import search_tool, read_financial_document   # correct import


# ----------- FREE LOCAL LLM (NO MONEY NEEDED) -----------

class DummyLLM:
    def invoke(self, prompt):
        return "Financial analysis complete. Revenue stable. Investment recommended with moderate risk."

llm = DummyLLM()


# ----------- FINANCIAL ANALYST -----------

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents and give investment insights",
    verbose=True,
    memory=True,
    backstory=(
        "You are a highly skilled financial analyst who reads financial "
        "documents and gives accurate investment advice."
    ),
    tools=[search_tool, read_financial_document],
    llm=None,   # 🔥 NO OPENAI
    max_iter=1,
    max_rpm=1,
    allow_delegation=True
)

# ----------- VERIFIER -----------

verifier = Agent(
    role="Financial Document Verifier",
    goal="Check whether uploaded file is valid financial document",
    verbose=True,
    memory=True,
    backstory="You verify financial documents carefully.",
    llm=None,
    max_iter=1,
    max_rpm=1,
    allow_delegation=True
)

# ----------- INVESTMENT ADVISOR -----------

investment_advisor = Agent(
    role="Investment Advisor",
    goal="Give investment suggestions based on analysis",
    verbose=True,
    backstory="Expert investment advisor",
    llm=None,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)

# ----------- RISK ASSESSOR -----------

risk_assessor = Agent(
    role="Risk Assessment Expert",
    goal="Analyze investment risk",
    verbose=True,
    backstory="Expert in financial risk analysis",
    llm=None,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)