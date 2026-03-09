# 🤖 RAG-Powered Data Documentation Chatbot

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F61?style=for-the-badge)

## 🎯 Problem
Data teams waste hours answering the same questions: "What does this metric mean?", "Where does this column come from?", "How often does this table refresh?"

## 💡 Solution
A RAG (Retrieval Augmented Generation) chatbot that indexes your data dictionaries, pipeline docs, and governance runbooks, then answers questions using LLM + vector search. Built with LangChain, OpenAI, and ChromaDB.

## 🏗 Architecture
```
Data Docs (Markdown/PDF)
    │
    ▼
Text Chunking → Embeddings (OpenAI) → ChromaDB Vector Store
                                            │
User Question → Embed Query → Similarity Search → Context
                                                      │
                                                      ▼
                                              LLM (GPT-4) → Answer
```

## 🚀 How to Run
```bash
pip install langchain openai chromadb tiktoken
export OPENAI_API_KEY=your_key
python src/index_docs.py
python src/chatbot.py "What is the churn rate metric?"
```

## 📜 License
MIT
