from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_ollama import OllamaLLM
#Embeddings
embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
#Load vector store
vector_store=Chroma(
    collection_name = "pdf_documents",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)
#Retreiver
retreiver = vector_store.as_retriever(
    search_kwargs={"k":2}
)
#Local LLM
llm = OllamaLLM(
    model="llama3.2"
)
#Ask Question
question = input("Ask question about ur PDf: ")

#Relevant chunks
results = retreiver.invoke(question)

#Combine chunks
context = "\n\n".join(
    document.page_content for document in results
)

#Prompt creation
prompt = f""""
You are a helpful assistant that answers questions about the PDF based ONLY on the information provided in the PDF.
If the answer is not present in the PDF say:
"I am sorry, I could not find the answer to your question in the PDF.

PDF Context:
{context}

Question:
{question}

Answer:
"""
#Answer generation
answer = llm.invoke(prompt)

#Answer 
print("\nAnswer:")
print(answer)