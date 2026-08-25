from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY")


def ingest_document(pdf_path):

    loader = PyPDFLoader(pdf_path)             # Read pdf
    documents = loader.load()


    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)   #convert to chunks 
    chunks = text_splitter.split_documents(documents)


    embeddings = GoogleGenerativeAIEmbeddings(model= "gemini-embedding-2-preview") # converts to the vector forms..
    Chroma.from_documents(
    documents = chunks,
    embedding = embeddings,                          #store it in ChromaDB
    persist_directory= "data/chroma_db"
    )

    return {"status": "success" , "chunks": len(chunks)}       # confirming the data ia stored


