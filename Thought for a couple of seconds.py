Thought for a couple of seconds

You will not get http://127.0.0.1:8001 URL for index.html because frontend is a separate static file.

Use one of these options.

Option 1: Open file directly

Go to this folder:

C:\Users\Administrator\Desktop\Python Projects\rag\company-rag-chatbot\frontend

Double-click:

index.html

Browser URL will look like:

file:///C:/Users/Administrator/Desktop/Python%20Projects/rag/company-rag-chatbot/frontend/index.html

This is okay for testing.

Option 2: Run frontend with Python server

Open new Git Bash:

cd ~/Desktop/Python\ Projects/rag/company-rag-chatbot/frontend
python -m http.server 5500

Then open this URL:

http://127.0.0.1:5500

or directly:

http://127.0.0.1:5500/index.html
Backend URL should remain

Your FastAPI backend is:

http://127.0.0.1:8001

Swagger docs:

http://127.0.0.1:8001/docs
Important frontend setting

Open:

frontend/script.js

Make sure this line is:

const API_BASE_URL = "http://127.0.0.1:8001/api";

Then frontend URL:

http://127.0.0.1:5500/index.html

will call backend API:

http://127.0.0.1:8001/api/upload
http://127.0.0.1:8001/api/chat
ok so what is next

Next, make this project interview-ready by adding 3 important features:

1. Document list API
2. Delete document API
3. Better source display in chat answer

Right now upload and chat are working, but the project has one issue: every uploaded file keeps adding chunks to ChromaDB. So we should add document management.

Step 1: Add document list and delete API

Open:

backend/app/services/vector_service.py

Add these functions at the bottom:

def list_indexed_documents() -> list[dict]:
    results = collection.get(include=["metadatas"])

    document_map = {}

    for metadata in results["metadatas"]:
        document_name = metadata.get("document_name")

        if document_name not in document_map:
            document_map[document_name] = 0

        document_map[document_name] += 1

    documents = []

    for document_name, chunk_count in document_map.items():
        documents.append({
            "document_name": document_name,
            "chunk_count": chunk_count
        })

    return documents


def delete_document_chunks(document_name: str) -> int:
    results = collection.get(
        where={"document_name": document_name}
    )

    ids = results.get("ids", [])

    if ids:
        collection.delete(ids=ids)

    return len(ids)
Step 2: Create document routes

Create new file:

backend/app/routes/document_routes.py

Add this code:

import os
from fastapi import APIRouter, HTTPException

from app.services.vector_service import list_indexed_documents, delete_document_chunks

router = APIRouter()

UPLOAD_DIR = "uploads"


@router.get("/documents")
def get_documents():
    documents = list_indexed_documents()

    return {
        "documents": documents,
        "total": len(documents)
    }


@router.delete("/documents/{document_name}")
def delete_document(document_name: str):
    deleted_chunks = delete_document_chunks(document_name)

    file_path = os.path.join(UPLOAD_DIR, document_name)

    if os.path.exists(file_path):
        os.remove(file_path)

    if deleted_chunks == 0:
        raise HTTPException(
            status_code=404,
            detail="Document not found in vector database"
        )

    return {
        "message": "Document deleted successfully",
        "document_name": document_name,
        "deleted_chunks": deleted_chunks
    }
Step 3: Register route in main.py

Open:

backend/app/main.py

Add this import:

from app.routes.document_routes import router as document_router

Then add this line with other routers:

app.include_router(document_router, prefix="/api")

Your router section should look like:

from app.routes.upload_routes import router as upload_router
from app.routes.chat_routes import router as chat_router
from app.routes.document_routes import router as document_router

app.include_router(upload_router, prefix="/api")
app.include_router(chat_router, prefix="/api")
app.include_router(document_router, prefix="/api")
Step 4: Restart backend

Stop backend:

CTRL + C

Run again:

uvicorn app.main:app --port 8001

Open:

http://127.0.0.1:8001/docs

You should now see:

GET /api/documents
DELETE /api/documents/{document_name}
Step 5: Test document list

In Swagger, run:

GET /api/documents

Expected response:

{
  "documents": [
    {
      "document_name": "Feb_2026_Report_v2.xlsx",
      "chunk_count": 260
    }
  ],
  "total": 1
}
Step 6: Improve chat source output

Currently /api/chat shows only document name. Better to show document name and chunk number.

Open:

backend/app/routes/chat_routes.py

Replace return section with:

@router.post("/chat")
def chat(request: ChatRequest):
    result = answer_question(request.question)

    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"],
        "context_chunks": [
            {
                "document_name": chunk["document_name"],
                "chunk_index": chunk["chunk_index"]
            }
            for chunk in result["context_chunks"]
        ]
    }

Now response will show:

{
  "question": "Summarize this report",
  "answer": "...",
  "sources": ["Feb_2026_Report_v2.xlsx"],
  "context_chunks": [
    {
      "document_name": "Feb_2026_Report_v2.xlsx",
      "chunk_index": 12
    }
  ]
}
Why this is important

Now your project has:

Upload document
Index into vector DB
Ask question
Answer with source
List uploaded documents
Delete documents

This looks much more complete for interview/demo.

After this, next improvement should be chat history + better frontend UI.

currently i dont want to add delete option, wanted to know what is the use of this project
Thought for a couple of seconds

This project is useful because it solves a very common company problem:

Company documents are stored in PDF, Excel, Word, SOP, reports, policies, manuals, and users waste time searching manually. This chatbot allows users to ask questions and get answers from those documents.

Simple meaning

Your project is like a company knowledge assistant.

Instead of opening Excel/PDF files and searching manually, user can ask:

What is the payment term?
Which products are mentioned in this report?
Summarize Feb 2026 report.
What is the leave policy?
What safety precautions are mentioned?
What are pending customer complaints?

The chatbot searches inside uploaded company documents and gives an answer.

Real use in company

For your organization, this can be used in many departments.

1. IT department

Upload documents like:

IT policy
Printer setup guide
VPN guide
SAP B1 user manual
Helpdesk SOP
Network checklist

Users can ask:

How to raise IT ticket?
How to configure printer?
What is the password policy?
What is the process for new laptop request?
2. Sales department

Upload:

Product catalog
Price list
Customer enquiry reports
Distributor policy
Sales target Excel

Sales team can ask:

What is the price of product X?
Which distributor has highest sales?
What was Feb 2026 sales summary?
What is the standard payment term?
3. Purchase department

Upload:

Vendor list
Quotation comparison Excel
Purchase policy
Approved vendor documents

Users can ask:

Who is approved vendor for this item?
Which vendor gave lowest price?
What is purchase approval process?
4. QA / QC department

Upload:

COA
MSDS
SOP
Testing method
Audit documents

Users can ask:

What is the test method for this chemical?
What safety instructions are mentioned?
What is the specification limit?
5. HR department

Upload:

Leave policy
Attendance policy
Joining form
Employee handbook

Employees can ask:

How many casual leaves are allowed?
What is office timing?
What is late mark policy?
Why this is called RAG

RAG means:

Retrieval-Augmented Generation

Normal chatbot answers from its own training knowledge.

But your project answers from your uploaded company documents.

Flow:

Upload document
↓
Extract text
↓
Create chunks
↓
Create embeddings
↓
Store in vector database
↓
User asks question
↓
System retrieves matching chunks
↓
LLM answers using document context

So it reduces wrong answers because it uses company document data.

Practical example

Suppose you upload this Excel:

Feb_2026_Report_v2.xlsx

Now instead of opening Excel manually, user asks:

Summarize Feb 2026 report.

The system searches relevant rows/columns and gives answer.

Or user asks:

Which products are mentioned in Feb 2026 report?

The system retrieves matching chunks and replies using Excel content.

Why this project is strong for interview

This project shows many important skills:

Python
FastAPI
File upload API
PDF/Excel/Word text extraction
Chunking
Embeddings
Vector database
ChromaDB
Ollama local LLM
RAG pipeline
Prompt engineering
Frontend integration
Docker basics

So in interview you can say:

I built a Company Document Chatbot using RAG. It allows users to upload PDF, Excel, Word, CSV, and text files. The backend extracts text, splits it into chunks, creates embeddings, stores them in ChromaDB, and retrieves relevant chunks when the user asks a question. The LLM then generates an answer using only the retrieved document context.

Business value

The main business value is:

Saves document search time
Reduces dependency on one person
Helps employees find answers quickly
Useful for SOP, policy, reports, manuals
Can work on internal company knowledge
Can be extended to SAP B1, helpdesk, HR, QA, sales
Your project current status

You have already completed the most important part:

FastAPI backend running
File upload working
Excel file indexed successfully
260 chunks created
Vector database working
Ollama embedding working

Now the next important thing is not delete option. The next important thing is:

Ask questions from uploaded document
Check answer quality
Improve frontend UI
Prepare interview explanation
Prepare README

So your next step should be:

Test /api/chat with 5–10 questions from your Excel file

Example:

{
  "question": "Summarize Feb 2026 report"
}

Then:

{
  "question": "Which products are mentioned in this report?"
}

Once answers are working, your project is ready for demo.