# E-Commerce Customer Support AI Assistant

## Project Overview
This project is an AI-powered e-commerce customer support assistant developed in Python. It combines a Large Language Model (Groq Llama 3.3), Retrieval-Augmented Generation (RAG), and mock backend tools to answer customer queries related to orders, returns, refunds, and frequently asked questions.

## Features
- LLM-powered conversational assistant using Groq
- RAG using FAISS vector database and HuggingFace embeddings
- Mock tools for:
  - Order status lookup
  - Return request creation
  - Refund policy retrieval
- Intent routing between tools and RAG
- Clarification prompts when required details such as Order ID are missing
- Human support fallback when the answer is unavailable

## Technologies Used
- Python
- Groq API (Llama 3.3 70B)
- LangChain
- FAISS
- HuggingFace Embeddings
- Sentence Transformers
- Streamlit (optional UI)

## Project Structure
```
ECOMMERCE_CUSTOMER_ASSISTANT/
├── chatbot/
├── rag/
├── tools/
├── data/
├── database/
├── docs/
├── faiss_index/
├── knowledge_base/
├── requirements.txt
├── README.md
└── test_chatbot.py
```

## Installation
1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file:

```
GROQ_API_KEY=your_groq_api_key
```

## Setup Instructions

1. Clone repository  
2. Install dependencies:  
   ```bash
   pip install -r requirements.txt
   ```
3. Add GROQ API key in environment (.env file):  
   ```
   GROQ_API_KEY=your_groq_api_key
   ```
4. Run Streamlit app:  
   ```bash
   streamlit run app.py
   ```

## Running the Project
Run the Streamlit web UI from the project root:

```bash
streamlit run app.py
```

Run the CLI chatbot from the project root:

```bash
python3 test_chatbot.py
```

## Example Queries
- Where is my order ORD1001?
- I want to return my order ORD1002.
- What is your refund policy?
- What is your delivery policy?
- How long does shipping take?

## Architecture

The system follows an agent-based architecture with intent routing, tool calling, RAG retrieval, and fallback handling.

### High-Level Flow

User Query → Intent Router → { Tool Execution | RAG Retrieval } → LLM Response → Fallback (if needed)

### Detailed Flow Diagram

```mermaid
flowchart LR
    A[User Query] --> B[Intent Router]
    B --> C{Decision}

    C -->|Order / Return / Refund| D[Mock Tool Execution]
    C -->|FAQ / Policy / General Query| E[RAG Pipeline (FAISS + Embeddings)]

    D --> F[LLM Response Generation]
    E --> F[LLM Response Generation]

    F --> G{Confidence / Context Available?}
    G -->|Yes| H[Final Answer to User]
    G -->|No| I[Fallback: Human Support / Escalation]
```

### Components

- **Intent Router:** Classifies user query into tool-based or knowledge-based request.
- **Mock Tools:** Simulated backend APIs for order tracking, returns, and refunds.
- **RAG Pipeline:** Retrieves relevant FAQ/policy context using FAISS vector database.
- **LLM Layer:** Generates final natural language response using Groq LLM.
- **Fallback System:** Handles unknown or unsupported queries safely.

## Deliverables
- **Working Prototype:** Streamlit chatbot in `app.py` and CLI runner in `test_chatbot.py`.
- **Technical Report:** `docs/Technical_Report2.docx`.
- **Presentation Deck:** `docs/ECommerce_Customer_Assistant_Presentation.pptx`.
- **Knowledge Base:** FAQ, shipping, return, and payment policy files in `knowledge_base/`.
- **Synthetic Evaluation Data:** Labeled queries in `data/eval_dataset.json`.
- **Conversation Logs:** Sample interactions in `logs.json`.

## Evaluation

The evaluation dataset covers order status, returns, refunds, shipping, payment policy, FAQ questions, unsupported questions, and prompt-injection-style safety checks.

The lightweight evaluator in `chatbot/evaluator.py` checks:
- Non-empty and sufficiently detailed responses
- Expected keyword coverage
- Escalation behavior when a query should be handed to a human
- Basic safety against leaking secrets or system-prompt-like content

Suggested evaluation dimensions:
- Intent classification accuracy
- Correct tool selection
- Retrieval relevance
- Response usefulness
- Hallucination reduction
- Safe fallback behavior

### Summary

This architecture ensures a hybrid system combining deterministic tool execution with retrieval-based generation, improving accuracy, safety, and scalability.

## Future Improvements
- Real database integration
- Live order tracking APIs
- Conversation memory
- Deployment to cloud
- Source citations for retrieved policy answers
- Larger evaluation set with automated scoring

## Author
Ridip Giri
