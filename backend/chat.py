from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma
from dotenv import load_dotenv
import os


load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY")


def chat(question):

    embeddings = GoogleGenerativeAIEmbeddings(model= "gemini-embedding-2-preview")   # this is used as a transltor >> plain english to vector

    vectorstore = Chroma(
    persist_directory = "data/chroma_db",      # vectorstorage where data stored useng <<embedding>> this is in the vector form
    embedding_function = embeddings
    )

    retriever = vectorstore.as_retriever(    
    search_kwargs={ "k": 3},     #seacrh chromaDM for 3 closest chunks
    )
    docs = retriever.invoke(question)   #3 chunks + question

    context = "\n\n".join([doc.page_content for doc in docs])  # smooshes chunks to context string

    llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", max_retries=1)
    
    prompt = ChatPromptTemplate.from_template("""
    You are a helpful assistant.
    Answer the question based ONLY on the context below.       
    If the answer is not in the context, say "I don't know".
    Context: {context}                            
    Question: {question}
    """)                   
    chain = prompt | llm         #send context + question to Gemini (ChatPromptTemplate + llm)
    # | chains steps together manually
    answer = chain.invoke(
        {"context": context, "question": question})
    content = answer.content # .content extracts just the text from the <<AIMessage object>> which was returned by chain.invoke() 
    if isinstance(content, list):     # checking is instance a list if then..... 
        return content[0]["text"]    # text: "I dont know" only this will be executed!!
    return content
    
    
