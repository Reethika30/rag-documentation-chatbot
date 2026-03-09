"""Index documentation into vector store."""
import os

def load_documents(docs_dir='docs'):
    documents = []
    for f in os.listdir(docs_dir):
        if f.endswith('.md') or f.endswith('.txt'):
            with open(os.path.join(docs_dir, f)) as fh:
                documents.append({'content': fh.read(), 'source': f})
    return documents

def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    for i in range(0, len(text), chunk_size - overlap):
        chunks.append(text[i:i+chunk_size])
    return chunks

def index_documents():
    """In production: uses LangChain + ChromaDB + OpenAI embeddings."""
    docs = load_documents()
    all_chunks = []
    for doc in docs:
        chunks = chunk_text(doc['content'])
        for chunk in chunks:
            all_chunks.append({'text': chunk, 'source': doc['source']})
    print(f"Indexed {len(all_chunks)} chunks from {len(docs)} documents")
    # In prod: embed with OpenAI and store in ChromaDB
    return all_chunks

if __name__ == '__main__':
    chunks = index_documents()
