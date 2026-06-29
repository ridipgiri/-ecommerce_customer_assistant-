from groq import Groq
from rag.embeddings import load_embeddings
from langchain_community.vectorstores import FAISS
import os

# Load Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Embeddings
embeddings = load_embeddings()

# Load FAISS
vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 4})


def ask(question: str) -> str:
    docs = retriever.invoke(question)
    context = "\n\n".join(d.page_content for d in docs)

    messages = [
        {
            "role": "system",
            "content": """
You are an e-commerce customer support assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, do NOT guess.
Instead reply:

'I couldn't find that information in our knowledge base. Let me connect you with a human support representative.'

Keep answers concise and professional.
"""
        },
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {question}"
        }
    ]

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.2
    )

    return response.choices[0].message.content