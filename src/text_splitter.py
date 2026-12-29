
from langchain_text_splitters import RecursiveCharacterTextSplitter

from document_loader import load_knowledge_base


def split_knowledge_base(text):

    # Initialize the text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    # Split the document into smaller chunks
    chunks = text_splitter.split_text(text)

    return chunks


if __name__ == "__main__":

    # Load the original knowledge base
    knowledge = load_knowledge_base()

    # Split the knowledge base
    chunks = split_knowledge_base(knowledge)

    # Display the results
    print("Text splitting completed successfully!")
    print(f"\nTotal number of chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks):
        print(f"\n--- Chunk {index + 1} ---")
        print(chunk)
