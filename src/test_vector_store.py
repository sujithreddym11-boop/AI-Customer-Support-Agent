
from document_loader import load_knowledge_base
from text_splitter import split_knowledge_base
from embeddings import create_embeddings
from vector_store import create_vector_store, search_vector_store
from sentence_transformers import SentenceTransformer

# 1. Load knowledge base
knowledge = load_knowledge_base()

# 2. Split into chunks
chunks = split_knowledge_base(knowledge)

# 3. Generate embeddings
embeddings = create_embeddings(chunks)

# 4. Create FAISS vector store
index, stored_chunks = create_vector_store(embeddings, chunks)

# 5. Load embedding model for customer query
model = SentenceTransformer("all-MiniLM-L6-v2")

# 6. Ask a sample customer question
query = "How many days do I have to return a product?"

query_embedding = model.encode(query)

# 7. Search FAISS
results = search_vector_store(
    index,
    query_embedding,
    stored_chunks,
    top_k=2
)

# 8. Display results
print("\nCustomer Question:", query)
print("\nRelevant Information:")

for result in results:
    print("\n", result)
