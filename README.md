# AgentDesk AI 🤖

An AI-powered personal productivity assistant built using Python, FastAPI, Ollama, MCP (Model Context Protocol), and SQLite.

AgentDesk AI allows users to interact with a local AI assistant using natural language to manage tasks and notes. It uses MCP tools to connect the AI agent with backend operations.

## 🚀 Features

- **AI Assistant:** Chat with a locally running Qwen 2.5 model.
- **Task Management:** Create, view, search, complete, and delete tasks.
- **Notes Management:** Create and retrieve notes.
- **MCP Integration:** Uses Model Context Protocol to connect AI with backend tools.
- **Activity Logs:** Tracks AI tool usage and results.
- **Dashboard:** A simple web interface for interacting with the assistant.

## 🛠️ Technologies Used

- Python
- FastAPI
- Ollama
- Qwen 2.5 (1.5B)
- Model Context Protocol (MCP)
- SQLite
- HTML
- CSS
- JavaScript

## 📂 Project Structure

```text
AgentDesk-AI/
├── backend/
│   ├── agent.py
│   ├── database.py
│   ├── main.py
│   ├── mcp_server.py
│   ├── test_mcp_client.py
│   ├── tools.py
│   └── requirements.txt
├── frontend/
│   └── index.html
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AgentDesk-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 5. Install and start Ollama

Download Ollama from https://ollama.com/

Pull the model:

```bash
ollama pull qwen2.5:1.5b
```

Make sure Ollama is running.

### 6. Start the application

From the project root:

```bash
python -m uvicorn main:app --reload --app-dir backend
```

### 7. Open the application

Visit:

```text
http://127.0.0.1:8000/app
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend status |
| POST | `/chat` | Interact with AI assistant |
| GET | `/tasks` | Retrieve tasks |
| GET | `/notes` | Retrieve notes |
| GET | `/activity` | Retrieve activity logs |

## 🧠 Architecture

Frontend → FastAPI Backend → AI Agent → Ollama

The AI agent communicates with an MCP server, which exposes tools for task and note management. SQLite stores application data and activity logs.

## 👨‍💻 Author

**Dhayapradeep B.**