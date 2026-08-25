from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import os
import shutil

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_ollama import OllamaLLM

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# FASTAPI
app = FastAPI()
# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# EMBEDDINGS
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
# VECTOR STORE
def create_vector_store():
    return Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )
# LLM
llm = OllamaLLM(
    model="llama3.2"
)
# QUESTION MODEL
class Question(BaseModel):
    question: str
# ASK QUESTION
@app.post("/ask")
def ask_question(data: Question):
    try:
        question = data.question
        print("Question:", question)

        # Load current vector store
        vector_store = create_vector_store()

        # Search PDF
        results = vector_store.similarity_search(
            question,
            k=3
        )
        # If nothing found
        if not results:
            return {
                "question": question,
                "answer": "No information found in the PDF."
            }
        # Create context
        context = "\n\n".join(
            [doc.page_content for doc in results]
        )
        print("Context found.")
        # Prompt for Llama
        prompt = f"""
You are an AI assistant that answers questions about a PDF.

IMPORTANT RULES:

1. Answer ONLY using the provided context.
2. Do not make up information.
3. If the answer is not present in the context,
   say: "I don't have enough information from the PDF."
4. Give a short and direct answer.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""
        # Generate answer
        answer = llm.invoke(prompt)
        return {
            "question": question,
            "answer": answer
        }
    except Exception as e:
        print("ASK ERROR:", str(e))
        return {
            "error": str(e)
        }
# UPLOAD PDF
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    try:
        print("Uploading:", file.filename)
        # Check PDF
        if not file.filename.lower().endswith(".pdf"):
            return {
                "error": "Please upload a PDF file."
            }

        # Create uploads folder
        os.makedirs("uploads", exist_ok=True)

        # Save PDF
        file_path = os.path.join(
            "uploads",
            file.filename
        )
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer
            )
        print("PDF saved:", file_path)
        # LOAD PDF
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        print(
            "Pages loaded:",
            len(documents)
        )
        # SPLIT PDF
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = splitter.split_documents(
            documents
        )
        print(
            "Chunks created:",
            len(chunks)
        )

        #VECTOR STORE
        
        vector_store = create_vector_store()
        # Delete old documents
        try:
            vector_store.delete_collection()
            print("Old vector store deleted.")
        except Exception:
            print("No old vector store to delete.")
        # Create fresh vector store
        vector_store = create_vector_store()
        # Add new PDF chunks
        vector_store.add_documents(
            chunks
        )
        print(
            "New PDF stored successfully."
        )
        return {
            "message": "PDF uploaded successfully",
            "filename": file.filename,
            "pages": len(documents),
            "chunks": len(chunks)
        }
    except Exception as e:
        print(
            "UPLOAD ERROR:",
            str(e)
        )
        return {
            "error": str(e)
        }