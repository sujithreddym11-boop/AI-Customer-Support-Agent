
from pathlib import Path


def load_knowledge_base():
    # Find the project directory
    project_dir = Path(__file__).resolve().parent.parent

    # Build the path to the knowledge base file
    file_path = project_dir / "data" / "knowledge_base.txt"

    # Open and read the document
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    return content

if __name__ == "__main__":
    knowledge = load_knowledge_base()

    print("Knowledge base loaded successfully!")
    print("\nDocument content:\n")
    print(knowledge)
