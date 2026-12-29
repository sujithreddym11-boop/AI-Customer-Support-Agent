
from sentence_transformers import SentenceTransformer

def create_embeddings(chunks):

    # Load the embedding model
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # Convert text chunks into numerical vectors
    embeddings = model.encode(chunks)

    print("Embeddings generated successfully!")
    print("Number of embeddings:", len(embeddings))
    print("Vector dimensions:", embeddings.shape[1])

    return embeddings
