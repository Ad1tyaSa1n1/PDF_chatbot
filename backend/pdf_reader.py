import pymupdf
from langchain_text_splitters import RecursiveCharacterTextSplitter
pdf_path = "Aditya_Saini_Resume.pdf"
document = pymupdf.open(pdf_path)
text = ""
for page in document:
    text += page.get_text()
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = text_splitter.split_text(text)
print("Total Chunks: ", len(chunks))
for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i+1} ---")
    print(chunk)