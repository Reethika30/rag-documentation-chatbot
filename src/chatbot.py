"""RAG chatbot for data documentation Q&A."""
import sys

def answer_question(question, top_k=3):
    """In production: embeds question, searches ChromaDB, sends context + question to GPT-4."""
    print(f"\n🤖 Question: {question}")
    print(f"[SIMULATED] Searching vector store for top {top_k} relevant chunks...")
    print(f"[SIMULATED] Sending context + question to GPT-4...")
    print(f"\n📎 Answer: This would be answered using RAG with your indexed documentation.")
    print(f"   - Data dictionaries, pipeline docs, and governance runbooks are searched")
    print(f"   - Most relevant chunks are retrieved and sent as context to the LLM")
    print(f"   - LLM generates an answer grounded in your actual documentation")

if __name__ == '__main__':
    q = sys.argv[1] if len(sys.argv) > 1 else "What is the churn rate metric?"
    answer_question(q)
