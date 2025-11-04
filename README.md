# 🤖 Smart AI Agent: RAG, Web Search & LangGraph

**Smart AI Agent** is an intelligent, hybrid AI system that combines **Retrieval-Augmented Generation (RAG)** with **real-time web search** to deliver highly accurate, context-aware answers. It features modular architecture, interactive UI, and full transparency in decision-making.

> ⚙️ Built with **LangGraph**, **FastAPI**, **Streamlit**, and **Pinecone**, this project bridges private knowledge and live web data for the best of both worlds.

---

## ✨ Key Features

* 🧠 **Hybrid AI with Intelligent Routing** — Dynamically switches between private RAG and live web search.
* 🌐 **User-Controlled Web Access** — Toggle web search on/off from the interface.
* 🔍 **Transparent Agent Trace** — Displays the agent’s internal reasoning, including routing and retrieval decisions.
* 📄 **Dynamic PDF Uploading** — Instantly embed and store documents into Pinecone vector DB.
* 🔁 **Persistent Conversation Memory** — Maintains context across user sessions with LangGraph checkpointing.
* 🧩 **Extensible Modular Design** — FastAPI backend + Streamlit frontend separation for scalability.

---

## 🏗️ Architecture Overview

| Layer              | Technology               | Purpose                                                |
| ------------------ | ------------------------ | ------------------------------------------------------ |
| **Frontend**       | Streamlit                | User chat UI, toggles, and trace viewer                |
| **Backend**        | FastAPI                  | API endpoints for chat, document upload, and inference |
| **Core Agent**     | LangGraph                | Handles reasoning, routing, and workflow               |
| **Knowledge Base** | Pinecone + HuggingFace   | Stores embeddings for document search                  |
| **External Tools** | Groq LLM + Tavily Search | LLM reasoning and web results                          |

---

## ⚙️ Tech Stack

* **Language:** Python 3.9+
* **Frontend:** Streamlit
* **Backend:** FastAPI
* **LLM Engine:** Groq (Llama 3 via LangChain)
* **Vector DB:** Pinecone
* **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2`
* **Search API:** Tavily
* **Agent Orchestration:** LangGraph

---

## 🚀 Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Adarsh152004/smart-ai-agent.git
cd smart-ai-agent
```

### 2️⃣ Create a Virtual Environment

```bash
uv venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

### 3️⃣ Create a `.env` File

```dotenv
GROQ_API_KEY="your_groq_api_key"
PINECONE_API_KEY="your_pinecone_api_key"
TAVILY_API_KEY="your_tavily_api_key"
FASTAPI_BASE_URL="http://localhost:8000"
```

---

## ▶️ Running the App

### Backend (FastAPI)

```bash
cd backend
uvicorn main:app --reload --port 8000
```

### Frontend (Streamlit)

```bash
cd frontend
streamlit run app.py
```

---

## 🧪 API Endpoints

### 📤 `/upload-document/`

Uploads a PDF and indexes it into Pinecone.

```bash
POST http://localhost:8000/upload-document/
```

### 💬 `/chat/`

Sends a query for response generation.

```json
{
  "session_id": "test-01",
  "query": "What are the symptoms of diabetes?",
  "enable_web_search": true
}
```

---

## 🌱 Future Enhancements

* 🧮 Calculator & calendar tool integration
* 🧠 Multi-query RAG and reranking
* 💾 Persistent chat memory database
* 🎨 Advanced UI themes with dark mode
* 🔐 User profiles & authentication

---

## 🤝 Contributing

Contributions are welcome!
Please open an issue or submit a pull request for improvements or bug fixes.

---

## 🧡 Built With

**LangGraph**, **FastAPI**, **Streamlit**, **Groq LLM**, **Pinecone**, and **Tavily Search**
