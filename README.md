# RAG Chatbot — Chat With Your PDFs

Upload a PDF and ask questions about it. The chatbot finds the most relevant passages in the document and answers using only those, so it doesn't make things up.

**Live demo:** https://rag-chatbot-silk-iota.vercel.app

## What it does

- Upload a PDF through the web app
- Ask questions in plain English about the document's content
- Answers come only from the uploaded document. If the answer isn't in it, the bot says "I don't know"

## Tech stack

| Layer | Tools |
|---|---|
| Frontend | React (Create React App) |
| Backend | FastAPI (Python), Uvicorn |
| RAG framework | LangChain |
| Embeddings and LLM | Google Gemini (via `langchain-google-genai`) |
| Vector database | ChromaDB (stored locally in `data/chroma_db`) |
| PDF parsing | PyPDF |

## How it works (RAG pipeline)

1. **Ingest** (`backend/ingest.py`): the PDF is read and split into chunks of 1,000 characters with a 200-character overlap, so context isn't cut off at chunk edges.
2. **Embed and store**: each chunk is turned into a vector with a Gemini embedding model and saved in ChromaDB.
3. **Retrieve** (`backend/chat.py`): the question is embedded the same way, and the 3 most similar chunks are pulled from ChromaDB.
4. **Generate**: the 3 chunks and the question go to a Gemini model with a prompt that says to answer only from the given context, or say "I don't know".

## API endpoints

| Method | Route | Purpose |
|---|---|---|
| POST | `/upload` | Upload a PDF, then chunk, embed and store it |
| POST | `/chat` | Send `{"question": "..."}` and get `{"answer": "..."}` |
| GET | `/` | Health check |

## Run locally

You need Python, Node.js, and a Google Gemini API key.

**Backend**

```bash
cd backend
pip install -r requirements.txt
mkdir data
echo "GEMINI_API_KEY=your_key_here" > .env
uvicorn main:app --reload
```

**Frontend**

```bash
cd frontend
npm install
npm start
```

The app opens at http://localhost:3000.

## Known limitations

- All uploaded PDFs are stored in one shared vector collection, so questions search across every document uploaded so far.
- Only text PDFs are supported. Scanned image PDFs have no text to read.
- Answers are based on the top 3 chunks, so questions that need information from many parts of a document may be incomplete.
- CORS is open to all origins, which is fine for a demo but should be locked down for production.

## Possible improvements

- Keep each uploaded document in its own collection, with a way to switch or delete documents
- Show the source page numbers for each answer
- Stream answers as they are generated
- Add conversation memory for follow-up questions

## Author

Yashika Janardhana — [GitHub](https://github.com/2907-Sony) · [LinkedIn](https://linkedin.com/in/yashika-s)
