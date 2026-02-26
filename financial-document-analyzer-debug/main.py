from fastapi import FastAPI, UploadFile, File, Form
import shutil
import os
from tools import read_financial_document   # import tool

app = FastAPI()

# ---------- HOME ----------
@app.get("/")
def home():
    return {"message": "Server running successfully"}

# ---------- ANALYZE ----------
@app.post("/analyze")
async def analyze_file(file: UploadFile = File(...), query: str = Form(...)):

    # create data folder
    os.makedirs("data", exist_ok=True)

    file_path = f"data/{file.filename}"

    # save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 🔥 read & analyze file
    analysis = read_financial_document(file_path)

    return {
        "status": "success",
        "file": file.filename,
        "query": query,
        "result": analysis
    }