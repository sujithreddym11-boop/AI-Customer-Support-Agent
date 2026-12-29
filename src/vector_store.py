
import faiss
import numpy as np

def create_vector_store(embeddings, chunks):

    # Convert embeddings into NumPy float32 format
    embeddings = np.array(embeddings).astype("float32")

    # Get embedding dimensions
    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatL2(dimension)

    # Store embeddings in FAISS
    index.add(embeddings)

    print("FAISS vector store created successfully!")
    print("Total vectors stored:", index.ntotal)

    return index, chunks


def search_vector_store(index, query_embedding, chunks, top_k=2):

    # Convert query embedding into required format
    query_embedding = np.array([query_embedding]).astype("float32")

    # Search similar vectors
    distances, indices = index.search(query_embedding, top_k)

    results = []

    for i in indices[0]:
        if i != -1:
            results.append(chunks[i])

    return results
