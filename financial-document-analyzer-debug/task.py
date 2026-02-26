from crewai import Task
from agents import financial_analyst, verifier, investment_advisor, risk_assessor

# Task 1: Read financial document
analyze_financial_document = Task(
    description="Read the financial document and extract important financial data and insights.",
    expected_output="Clear summary of financial document with key financial numbers and performance.",
    agent=financial_analyst
)

# Task 2: Verify document
verify_document = Task(
    description="Verify whether the uploaded file is a proper financial document.",
    expected_output="Confirmation whether document is valid financial document or not.",
    agent=verifier
)

# Task 3: Investment advice
investment_advice = Task(
    description="Give investment advice based on financial analysis.",
    expected_output="Smart investment suggestions based on document.",
    agent=investment_advisor
)

# Task 4: Risk analysis
risk_analysis = Task(
    description="Analyze risk level of investment.",
    expected_output="Low, Medium, High risk explanation.",
    agent=risk_assessor
)