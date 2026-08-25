from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
pdf_path = "Aditya_Saini_Resume.pdf"
# Loading PDF
loader = PyPDFLoader(pdf_path)
documents = loader.load()
print("Pages Loaded:", len(documents))
#Text Splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = text_splitter.split_documents(documents)
print("Total Chunks:", len(chunks))