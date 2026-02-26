# Financial Document Analyzer – Wingify Debug Assignment

## Overview
This project was provided as part of Wingify (VWO) Generative AI Internship Debug Assignment.

The task was to debug and fix a broken financial document analyzer built using CrewAI and FastAPI.

I have successfully fixed the issues and made the system fully functional.

## Bugs Fixed
- Fixed server not starting issues
- Fixed import and dependency errors
- Fixed CrewAI agent execution issues
- Fixed file reading and processing bugs
- Removed API key from repository and secured environment variables
- Cleaned and structured code

## Setup Instructions

1. Clone repository  
git clone https://github.com/navneet808/financial-document-analyzer

2. Install dependencies  
pip install -r requirements.txt

3. Run server  
uvicorn main:app --reload

4. Open API docs  
http://127.0.0.1:8000/docs

Upload document and analyze.

## API Endpoint
POST /analyze  
Upload financial file and get analysis.

## Tech Used
Python, FastAPI, CrewAI