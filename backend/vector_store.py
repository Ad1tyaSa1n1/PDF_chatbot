from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
#PDF Load
loader = PyPDFLoader("Aditya_Saini_Resume.pdf")
documents= loader.load()
print("Pages Loaded:",len(documents))
#Chunk Splitter
text_splitter= RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = text_splitter.split_documents(documents)
print("Total Chunks: ", len(chunks))
#Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
#Storing
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="pdf_documents",
    persist_directory="./chroma_db"
)
print("PDF chunks stored successfully.")
