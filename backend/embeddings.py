from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector=embeddings.embed_query("This is a test sentence.")
print("Vector length:", len(vector))
print("First 5 values:", vector[:5])