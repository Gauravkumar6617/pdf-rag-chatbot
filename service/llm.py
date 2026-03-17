from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Grok uses the OpenAI SDK — just point base_url to xAI
client = OpenAI(
    api_key=os.getenv("GROK_API_KEY"),
    base_url="https://api.groq.com/openai/v1"   # Grok's API endpoint
)

def get_chat_response(messages: list) -> str:
    """Regular chat (Project 1 feature — unchanged)"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",    # Grok's model name
        messages=messages
    )
    return response.choices[0].message.content


def get_rag_response(context: str, question: str) -> str:
    """
    RAG-specific call — injects the PDF context into the prompt
    Claude (or Grok here) answers based ONLY on the given context
    """

    # This is the core RAG prompt — context is the retrieved PDF chunks
    prompt = f"""You are a helpful assistant. Answer the question based ONLY on the context below.
If the answer is not in the context, say "I could not find that in the document."

Context:
{context}

Question: {question}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
