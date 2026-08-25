# 🤖 AI PDF Chatbot & Agent

An AI-powered PDF question-answering system that allows users to upload PDF documents and ask questions about their content.

The project uses **LangChain**, **LangGraph**, **local Hugging Face embeddings**, **Supabase Vector Store**, and an **LLM** to build a Retrieval-Augmented Generation (RAG) pipeline.

---

## 🚀 Features

- 📄 Upload and process PDF documents
- 🔍 Extract text from PDFs using PyMuPDF
- ✂️ Split documents into smaller chunks using LangChain
- 🧠 Generate semantic embeddings using Hugging Face
- 🗄️ Store document embeddings in a vector database
- 🔎 Retrieve relevant document sections based on user questions
- 💬 Generate answers using an LLM
- 🧩 LangGraph-based workflow orchestration
- ⚡ Support for conversational question answering
- 📚 Display relevant document sources
- 🔐 Environment-variable based API configuration

---

## 🏗️ Architecture

```text
                    ┌──────────────────┐
                    │    PDF Upload    │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │     PyMuPDF      │
                    │  Text Extraction │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │ LangChain Text   │
                    │    Splitter      │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │    Embeddings    │
                    │ Hugging Face     │
                    │ MiniLM Model     │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │ Vector Database  │
                    │    Supabase      │
                    └────────┬─────────┘
                             │
                      User Question
                             │
                             ▼
                    ┌──────────────────┐
                    │    Retriever     │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │       LLM        │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │    AI Answer     │
                    └──────────────────┘

🛠️ Technologies Used
Technology	Purpose
Python	Backend development
LangChain	LLM application framework
LangGraph	Workflow and agent orchestration
PyMuPDF	PDF text extraction
Hugging Face	Local text embeddings
Sentence Transformers	Embedding model
Supabase	Vector database
Next.js	Frontend
React	User interface
Tailwind CSS	UI styling
Git & GitHub	Version control
📂 Project Structure
AI PDF chatbot/
│
├── backend/
│   │
│   ├── venv/
│   │
│   ├── pdf_reader.py
│   ├── embeddings.py
│   ├── requirements.txt
│   ├── .env
│   └── sample.pdf
│
├── frontend/
│   │
│   ├── app/
│   ├── components/
│   ├── public/
│   └── package.json
│
├── README.md
└── .gitignore

The venv folder should not be uploaded to GitHub.

⚙️ Installation
1. Clone the Repository
git clone https://github.com/YOUR_USERNAME/ai-pdf-chatbot.git

Move into the project:

cd "AI PDF chatbot"
2. Create the Python Virtual Environment

Make sure Python 3.12 is installed.

py -3.12 -m venv backend/venv

Activate it:

Windows PowerShell
.\backend\venv\Scripts\Activate.ps1

You should see:

(venv)

at the beginning of your terminal.

3. Install Python Dependencies
python -m pip install -r backend/requirements.txt

If you don't have requirements.txt yet, install the main packages:

python -m pip install PyMuPDF
python -m pip install langchain
python -m pip install langchain-text-splitters
python -m pip install langchain-huggingface
python -m pip install sentence-transformers
📄 PDF Processing

The project first extracts text from a PDF using PyMuPDF.

Example:

import pymupdf

document = pymupdf.open("sample.pdf")

text = ""

for page in document:
    text += page.get_text()

print(text)

The extracted text is then divided into smaller chunks.

✂️ Text Chunking

LangChain's RecursiveCharacterTextSplitter is used to divide large documents into manageable pieces.

from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_text(text)
Why chunk documents?

Large PDFs can contain thousands of words.

Instead of sending the entire PDF to the LLM, the system:

PDF
 ↓
Text
 ↓
Small Chunks
 ↓
Embeddings
 ↓
Vector Database

This makes information retrieval faster and more relevant.

🧠 Embeddings

This project uses a local Hugging Face embedding model instead of OpenAI embeddings.

Model:

sentence-transformers/all-MiniLM-L6-v2

Example:

from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector = embeddings.embed_query(
    "What is the company headquarters?"
)

print(len(vector))

The model produces a 384-dimensional vector.

Using local embeddings means:

No OpenAI embedding API required
No embedding API credits required
Embeddings are generated locally
Lower cost for development and experimentation
🔎 Retrieval-Augmented Generation

The chatbot follows a RAG architecture.

User Question
      ↓
Convert Question → Embedding
      ↓
Vector Similarity Search
      ↓
Retrieve Relevant PDF Chunks
      ↓
Send Context + Question to LLM
      ↓
Generate Answer

For example:

User:

Where is NovaTech Solutions headquartered?

The retriever searches the stored document chunks and finds:

NovaTech Solutions is headquartered in Chennai, India.

The LLM then uses this information to generate the final response.

🧩 LangGraph Workflow

LangGraph is used to organize the chatbot workflow into nodes.

Example:

                User Question
                      │
                      ▼
              ┌───────────────┐
              │ Analyze Query │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │    Retrieve   │
              │ PDF Chunks    │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Generate      │
              │ Answer        │
              └───────┬───────┘
                      │
                      ▼
                 Final Answer

LangGraph makes the workflow easier to:

Organize
Debug
Extend
Visualize
Add additional decision-making steps
🗄️ Vector Database

Supabase is used as the vector database.

The database stores:

Document Chunk
      +
Embedding Vector
      +
Metadata

When a user asks a question, the system performs a similarity search to find the most relevant chunks.

🔐 Environment Variables

Create a .env file inside the backend:

SUPABASE_URL=your_supabase_url
SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key

LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=pdf-chatbot

If your selected LLM requires an API key, add it here as well.

⚠️ Never upload .env to GitHub.

Add this to .gitignore:

venv/
.venv/
.env
__pycache__/
*.pyc
node_modules/
.next/
🧪 Testing

A sample PDF is included for testing.

Example questions:

Where is NovaTech Solutions headquartered?
How many engineering employees are there?
What products does NovaTech offer?
What database does the company commonly use?
What is the annual technology budget?
📊 Example Workflow
Step 1 — Upload PDF
sample.pdf
Step 2 — Extract Text
PyMuPDF
Step 3 — Create Chunks
Chunk 1
Chunk 2
Chunk 3
...
Step 4 — Generate Embeddings
384-dimensional vectors
Step 5 — Store
Supabase Vector Database
Step 6 — Ask Question
"What products does NovaTech offer?"
Step 7 — Retrieve

Relevant chunks are retrieved.

Step 8 — Generate

The LLM generates the final answer using the retrieved context.

🎯 Future Improvements

Possible improvements include:

 Multi-PDF conversations
 Persistent chat history
 User authentication
 PDF page references
 Source citations
 Streaming responses
 Better document metadata
 Hybrid keyword + vector search
 Reranking retrieved documents
 Multiple embedding models
 Support for DOCX and TXT files
 Voice-based questions
 Cloud deployment
 Agentic tool calling
 Advanced LangGraph routing
💡 What I Learned

Through this project, I explored:

PDF document processing
Natural Language Processing
Text chunking
Vector embeddings
Semantic search
Retrieval-Augmented Generation (RAG)
Vector databases
LangChain
LangGraph
LLM integration
Backend API development
Environment variable management
AI application architecture
📌 Project Status

🚧 Currently under development

The core PDF extraction and text chunking pipeline has been implemented. Local embedding generation is being integrated before connecting the retrieval pipeline and vector database.

👨‍💻 Author

Aditya Saini

Computer Science Undergraduate
SRM University
