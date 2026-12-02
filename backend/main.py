from fastapi import FastAPI, File, UploadFile
import shutil
import os
from pydantic import BaseModel
from ingest import ingest_document 
from chat import chat
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

@app.post("/upload")
def upload_file(file: UploadFile = File()):
    os.makedirs("data", exist_ok=True)
    file_path = f"data/{file.filename}"
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    result = ingest_document(file_path)
    return result   


class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    answer = chat(request.question)
    return {"answer": answer}



@app.get("/")
def home():
    return {"message": "RAG api is running SUCCESFULLY!"}