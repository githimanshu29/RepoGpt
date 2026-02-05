# RepoGpt 🤖

RepoGpt is an AI-powered GitHub Repository Intelligence System that allows you to chat with any GitHub repository and understand code like a senior developer.

## 🚀 Features

- Pull entire GitHub repositories
- Analyze folder structure
- Read & chunk source code
- Generate embeddings
- Store vectors in ChromaDB
- Chat with repositories using Gemini
- Multi-repo memory isolation

## 🧠 Tech Stack

- Python
- LangChain
- ChromaDB
- SentenceTransformers
- Gemini API
- GitPython

## ▶️ How To Run

```bash
git clone <your-repo-url>
cd RepoMind
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
create .env(GEMINI_API_KEY=your_key_here)
python pipeline.py
python qna_agent.py
```
