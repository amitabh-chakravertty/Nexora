# Nexora

Nexora is a full-stack agentic AI chatbot built with FastAPI, LangChain, LangGraph, OpenAI, Tavily, SQLite, and ChromaDB. It provides streaming chat responses, multiple model selection, document upload and retrieval, web search, persistent conversations, long-term memory, and voice dictation.

## Features

- Streaming chat with Server-Sent Events (SSE)
- Multiple selectable OpenAI chat models
- Conversation history persisted in SQLite
- LangGraph agent state checkpoints
- Retrieval-Augmented Generation (RAG) for uploaded documents
- Support for PDF, DOCX, TXT, MD, PY, and CSV uploads
- Web search through Tavily
- Built-in calculator tool
- Thread-specific saved memory
- Voice dictation in supported browsers
- Responsive web interface
- Per-conversation document and memory cleanup

## Architecture

```mermaid
flowchart TD
    User([User])
    User --> UI[Web chat interface<br/>templates/index.html]
    UI -->|Create or select thread_id| Session[Conversation state<br/>active thread and chat history]
    UI -->|Chat message and selected model| Input[HumanMessage + thread_id]
    Input --> API[FastAPI routes<br/>app.py]
    API -->|SSE streaming request| Graph[LangGraph agent<br/>MessagesState]
    Graph --> ChatNode[Chatbot node]
    ChatNode -->|Conversation messages| Model[ChatOpenAI<br/>Selected GPT model]
    Model -->|Stream AI response chunks| API
    API -->|Server-Sent Events| UI
    Graph -->|Tool calls| Tools[ToolNode]
    Tools --> Calculator[Calculator]
    Tools --> WebSearch[Tavily web search]
    Tools --> RAG[Document RAG search]
    Tools --> Memory[Long-term memory]
    Calculator --> Graph
    WebSearch --> Graph
    RAG --> Graph
    Memory --> Graph
    UI -->|Upload PDF, DOCX, TXT, MD, PY or CSV| Upload[FastAPI upload route]
    Upload --> Extract[Document loading and text splitting]
    Extract --> Embeddings[OpenAI text embeddings]
    Embeddings --> Chroma[(ChromaDB<br/>chroma_db)]
    RAG -->|Thread-filtered similarity search| Chroma
    Graph <-->|Save and restore state by thread_id| Saver[SqliteSaver]
    Saver --> Checkpoints[(SQLite checkpoints<br/>data/langgraph_checkpoints.sqlite)]
    API -->|Save conversations, messages and memory| SQLAlchemy[SQLAlchemy database helpers]
    SQLAlchemy --> SQLite[(chatbot_memory.db<br/>data/chatbot_memory.db)]
    UI -->|List, open or delete conversations| API
    API -->|Read or delete threads| SQLAlchemy
    SQLAlchemy -->|Delete checkpoints and document vectors| Cleanup[Thread cleanup]
    Cleanup --> Checkpoints
    Cleanup --> Chroma
```

### Request flow

1. The frontend sends a message and thread ID to `/chat/stream`.
2. FastAPI creates or updates the conversation and saves the user message.
3. LangGraph selects the requested model and determines whether tools are needed.
4. The response streams token-by-token to the browser through SSE.
5. The complete assistant response is saved to SQLite.
6. Document searches and memory operations are scoped to the active thread.

## Project Structure

```text
Nexora/
├── app.py                # FastAPI routes and SSE chat streaming
├── agent.py              # LangGraph agent, models, prompts, and checkpointer
├── tools.py              # Agent tools: calculator, RAG, memory, web search
├── rag.py                # Document loading, splitting, embeddings, and retrieval
├── database.py           # SQLAlchemy models and conversation persistence
├── tests/                # Automated unittest suite
│   ├── __init__.py
│   ├── test_agent.py
│   ├── test_rag.py
│   └── test_tools.py
├── templates/
│   └── index.html        # Web chat interface
├── requirements.txt      # Python dependencies
├── Dockerfile            # Container image definition
├── .dockerignore         # Files excluded from Docker build context
├── uploads/              # Uploaded source documents
├── chroma_db/            # Local Chroma vector database
├── data/                 # Local SQLite databases and checkpoints
├── .gitignore
├── LICENSE
└── README.md
```

`uploads/`, `chroma_db/`, `data/`, `.env`, virtual environments, and `.vscode/` are local-only and should not be committed.

## Requirements

- Python 3.14 recommended
- OpenAI API access
- Tavily API access
- PowerShell on Windows, or a compatible terminal

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/amitabh-chakravertty/Nexora.git
cd Nexora
```

### 2. Create and activate a virtual environment

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If script execution is blocked:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENAI_MODEL=gpt-5-nano
```

Keep real API keys out of source control.

## Running the Application

Start the FastAPI server:

```powershell
python app.py
```

The application runs at:

```text
http://localhost:8080
```

Alternatively, run with Uvicorn:

```powershell
uvicorn app:app --host 0.0.0.0 --port 8080 --reload
```

### Run with Docker

Build the image from the project root:

```powershell
docker build -t nexora .
```

Run the container, providing API keys from the local `.env` file and mounting persistent storage:

```powershell
docker run --name nexora `
  --env-file .env `
  -p 8080:8080 `
  -v "${PWD}/data:/app/data" `
  -v "${PWD}/chroma_db:/app/chroma_db" `
  -v "${PWD}/uploads:/app/uploads" `
  nexora
```

Open `http://localhost:8080`. The mounted folders preserve conversation data, document vectors, and uploaded files when the container is stopped or replaced. `.env` and local runtime data are excluded from the Docker build context.

## Available Models

The frontend currently offers:

- `gpt-5-nano`
- `gpt-6-luna`
- `gpt-4o-mini`
- `gpt-5-mini`

The model is validated by `normalize_model_name()`. An unknown or missing model falls back to `OPENAI_MODEL`, or `gpt-5-nano` when no environment override is configured.

## Using the Application

### Chat

- Create a new chat from the sidebar
- Select a model from the input toolbar
- Ask a normal question or request a tool
- View token-by-token responses
- Reopen previous conversations from Recent Chats

### Document RAG

1. Upload a supported file with the attachment button.
2. Wait for the document to be split and stored in ChromaDB.
3. Ask a question that references the uploaded document.
4. Nexora retrieves only document content associated with the active thread.

### Memory

Ask Nexora to remember a preference or fact. Memory is stored in SQLite and scoped to the conversation thread.

### Web Search

Ask about news, current events, recent updates, prices, releases, or other time-sensitive information. The agent uses Tavily and summarizes the returned results.

### Voice Dictation

Use the microphone button in Chrome or Edge. Browser microphone permissions are required.

## REST API

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Render the chat interface |
| `GET` | `/conversations` | List conversations |
| `GET` | `/history/{thread_id}` | Get messages for a conversation |
| `DELETE` | `/conversations/{thread_id}` | Delete a conversation and associated data |
| `POST` | `/upload` | Upload a document for RAG |
| `POST` | `/chat/stream` | Stream an agent response |

### Chat stream request

```json
{
  "message": "Summarize the uploaded document",
  "thread_id": "conversation-id",
  "model": "gpt-5-nano"
}
```

Chat responses use Server-Sent Events:

```text
data: {"token": "response text"}

data: {"done": true}
```

## Data and Storage

The application stores local runtime state in:

- `data/chatbot_memory.db`: conversations, messages, and long-term memory
- `data/langgraph_checkpoints.sqlite`: LangGraph thread checkpoints
- `chroma_db/`: document embeddings and vector records
- `uploads/`: uploaded source files

Deleting a conversation removes its messages, memory, LangGraph checkpoint data, and thread-specific document vectors.

## Development

Run the automated unittest suite:

```powershell
python -m unittest discover -s tests -v
```

The tests validate agent model fallback, calculator behavior, and document text extraction without sending external API requests.

## Troubleshooting

### Missing API key

Verify `.env` exists and contains valid `OPENAI_API_KEY` and `TAVILY_API_KEY` values.

### Module not found

Activate the virtual environment and reinstall dependencies:

```powershell
python -m pip install -r requirements.txt
```

### Port already in use

Change the port in `app.py`, or start Uvicorn on another port:

```powershell
uvicorn app:app --host 0.0.0.0 --port 8081 --reload
```

### Voice dictation unavailable

Use Chrome or Edge and allow microphone access for `localhost`.

## Security Notes

- Never commit `.env` or API keys
- Do not commit `data/`, `chroma_db/`, `uploads/`, or `.vscode/`
- The calculator tool evaluates constrained expressions rather than arbitrary Python
- Uploaded files and stored conversations are local and should be protected appropriately

## License

See [LICENSE](LICENSE) for license information.
