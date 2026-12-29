
# AI Agent for Automated Customer Support

An intelligent customer support application combining Agentic AI,
Retrieval-Augmented Generation (RAG), semantic search, and automatic
function calling to provide context-aware customer assistance.

Built using Python, Gemini API, LangChain, FAISS, and Streamlit.

## Overview

Traditional customer support chatbots are often limited to predefined
responses. This project combines a Large Language Model with a
knowledge retrieval pipeline and custom Python tools to answer
customer questions and perform support-related operations.

The application simulates an e-commerce customer support system
called TechStore.

## Key Features

- LLM-driven automatic tool selection and execution.
- Retrieval-Augmented Generation for company policy questions.
- Semantic search using FAISS vector indexing.
- Order tracking using a simulated order database.
- Refund status checking.
- Support ticket creation with explicit customer confirmation.
- Conversational memory and follow-up question handling.
- Input validation and invalid order handling.
- Prompt-based out-of-domain question handling.
- Model fallback within the RAG generation pipeline.
- Interactive Streamlit chat interface.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend development |
| Gemini API | LLM reasoning and response generation |
| LangChain | Document splitting |
| Sentence Transformers | Text embedding generation |
| FAISS | Vector indexing and semantic search |
| Streamlit | Interactive web interface |
| JSON | Simulated order database and ticket storage |
| Python-dotenv | Environment variable management |

## System Architecture

```mermaid
flowchart TD
    A[Customer] --> B[Streamlit Interface]
    B --> C[Gemini AI Agent]
    M[Conversation Memory] --> C

    C --> D[Policy Search Tool]
    C --> E[Order Tracking Tool]
    C --> F[Refund Status Tool]

    D --> H[Query Embedding]
    H --> I[FAISS Vector Search]
    I --> J[Relevant Policy Chunks]
    J --> K[Gemini Response Generation]

    E --> L[Orders JSON Database]
    F --> L

    K --> N[Final Response]
    L --> C
    C --> N

    B --> G[Explicit Ticket Confirmation]
    G --> P[Support Ticket Tool]
    P --> O[Local Tickets JSON]
    O --> N

    N --> B
```

## RAG Pipeline

1. Load company policies from the knowledge base.
2. Split documents into smaller overlapping chunks using LangChain.
3. Generate 384-dimensional embeddings using all-MiniLM-L6-v2.
4. Store document embeddings in a FAISS vector index.
5. Convert customer questions into query embeddings.
6. Retrieve relevant document chunks using L2 distance.
7. Provide retrieved context to Gemini.
8. Generate knowledge-grounded customer support responses.

## Agentic AI Capabilities

The Gemini model selects appropriate tools based on customer intent.

| Tool | Functionality |
|------|---------------|
| Policy Search | Retrieves relevant company policies using RAG |
| Order Tracking | Retrieves order and delivery information |
| Refund Tracking | Retrieves refund status |
| Support Ticket | Creates a local ticket after explicit confirmation |

Read-only tools are exposed to Gemini through automatic function
calling. Ticket creation is controlled separately through an explicit
confirmation command to prevent unintended data modifications.

## Project Structure

```text
AI-Customer-Support-Agent/
├── data/
│   ├── knowledge_base.txt
│   └── orders.json
├── src/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── test_embeddings.py
│   ├── test_vector_store.py
│   ├── gemini_client.py
│   ├── conversation_memory.py
│   ├── rag_pipeline.py
│   ├── tools.py
│   └── agent.py
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sujithreddym11-boop/AI-Customer-Support-Agent.git
cd AI-Customer-Support-Agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Obtain an API key from Google AI Studio:

https://aistudio.google.com/

Never commit your actual API key to GitHub.

### 5. Launch the application

```bash
streamlit run app.py
```

Open the application at:

http://localhost:8501

## Example Customer Queries

| Customer Query | Expected Behavior |
|----------------|-------------------|
| Where is my order ORD1001? | Retrieves shipment status |
| Check refund for ORD1002 | Retrieves refund status |
| Can I return a laptop? | Retrieves relevant return policy |
| What are the conditions? | Uses conversational context |
| Track order ORD9999 | Handles invalid order ID |
| Can you write a Java program? | Redirects unsupported questions |
| confirm ticket: Damaged laptop | Creates a local support ticket |

## Testing and Validation

The application has been manually tested for:

- Automatic tool selection
- Order status retrieval
- Refund status retrieval
- Knowledge base retrieval
- Invalid order handling
- Missing order ID handling
- Local support ticket creation
- Out-of-domain question handling
- Streamlit frontend integration
- Graceful handling of temporary API errors

## Limitations

- Uses simulated customer order data.
- Support tickets are stored locally rather than sent to a real team.
- Does not include customer authentication or authorization.
- API availability and response times depend on Gemini services.
- Agent-level automatic model fallback is not yet implemented.
- Dependencies are not currently pinned to exact versions.
- Prompt-based safeguards do not guarantee complete hallucination prevention.

## Future Improvements

- Integration with real e-commerce APIs.
- PostgreSQL or MongoDB database integration.
- Customer authentication and authorization.
- Improved API retry and fallback mechanisms.
- Automated RAG evaluation.
- Persistent conversation history.
- Human support escalation.
- Cloud deployment and monitoring.

## Author

**Sujith Reddy Muthyamgari**

B.Tech, National Institute of Technology, Warangal

GitHub: https://github.com/sujithreddym11-boop

---

Developed as a practical project to explore Agentic AI,
Retrieval-Augmented Generation, Large Language Models,
semantic search, and intelligent customer support automation.
