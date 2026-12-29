
from document_loader import load_knowledge_base
from text_splitter import split_knowledge_base
from embeddings import create_embeddings

# Load knowledge base
knowledge = load_knowledge_base()

# Split knowledge base
chunks = split_knowledge_base(knowledge)

print("Total chunks:", len(chunks))

# Generate embeddings
embeddings = create_embeddings(chunks)

print("Embedding test completed successfully!")
