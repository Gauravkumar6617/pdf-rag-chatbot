# PDF RAG Chatbot

A FastAPI-based Retrieval-Augmented Generation (RAG) chatbot that answers questions about PDF documents using vector embeddings and LLM integration.

## Features

- **PDF Upload & Indexing** - Upload PDFs and automatically split them into chunks
- **Vector Embeddings** - Uses SentenceTransformer for semantic search
- **ChromaDB Storage** - Stores and retrieves document embeddings efficiently
- **RAG Pipeline** - Combines retrieved context with Grok LLM for accurate answers
- **FastAPI** - Modern, fast web framework for Python
- **Text Cleaning** - Handles corrupted/garbled text from PDF extraction

## Architecture

```
pdf-rag-chatbot/
├── main.py                 # FastAPI app entry point
├── config.py              # Configuration
├── model/
│   └── chat.py           # Pydantic models for requests/responses
├── router/
│   └── rag.py            # RAG endpoints (/upload, /ask)
├── service/
│   ├── pdf.py            # PDF loading and text cleaning
│   ├── llm.py            # LLM integration (Grok)
│   └── vector_Store.py   # ChromaDB vector storage and search
└── requirements.txt      # Python dependencies
```

## Setup

### 1. Clone and Navigate
```bash
cd /home/gaurav/ai_project/pdf-rag-chatbot
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file in the project root:
```
GROK_API_KEY=your_grok_api_key_here
```

### 5. Run the Application
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Health Check
```bash
GET /health
```
Returns: `{"status": "ok"}`

### Upload PDF
```bash
POST /rag/upload
```
Request body:
```json
{
  "file_path": "/path/to/document.pdf"
}
```
Response:
```json
{
  "message": "PDF uploaded and indexed successfully",
  "chunks_stored": 45
}
```

### Ask Question
```bash
POST /rag/ask
```
Request body:
```json
{
  "question_asked": "What is the total score in the exam?"
}
```
Response:
```json
{
  "question": "What is the total score in the exam?",
  "answer": "The final score is 0.00",
  "context_used": "..."
}
```

## Technologies Used

- **FastAPI** - Web framework
- **ChromaDB** - Vector database
- **SentenceTransformer** - Embedding model (all-MiniLM-L6-v2)
- **Grok API** - LLM for answer generation
- **LangChain** - PDF loading and text splitting
- **Pydantic** - Data validation

## Key Features

### PDF Processing
- Loads PDFs using PyPDFLoader
- Splits text into 500-character chunks with 50-character overlap
- Cleans corrupted text (removes null bytes, fixes spacing)
- Handles complex PDF formats gracefully

### Semantic Search
- Converts user queries to embeddings
- Searches ChromaDB for top 3 most similar chunks
- Returns relevant context to the LLM

### RAG Pipeline
1. User uploads PDF
2. Text is extracted, cleaned, and chunked
3. Chunks are embedded and stored in ChromaDB
4. User asks a question
5. System retrieves relevant chunks
6. Grok LLM generates answer based on context

## Future Enhancements

- [ ] Support for multiple PDFs simultaneously
- [ ] Fine-tuned embedding models
- [ ] Document metadata extraction
- [ ] Query rewriting for better search
- [ ] Streaming responses
- [ ] Web UI dashboard
- [ ] Chat history management

## Troubleshooting

### Issue: "I could not find that in the document"
- Ensure the PDF was uploaded successfully
- Try rephrasing your question
- Check that ChromaDB collection has chunks stored

### Issue: Corrupted text in responses
- PDFs with scanned images may have OCR issues
- Use text-based PDFs for best results
- The system now includes text cleaning for most cases

## Development

To run with debug logging:
```bash
uvicorn main:app --reload --log-level debug
```

To check stored embeddings:
```python
from service.vector_Store import collection
print(collection.get())
```

## License

MIT License - Feel free to use for personal or commercial projects

## Support

For issues or questions, please check:
1. `.env` file is properly configured with GROK_API_KEY
2. All dependencies are installed: `pip install -r requirements.txt`
3. PDF file path is correct and file exists
