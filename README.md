# multi-agent-project

A multi-agent web application built with **Python 3.12**, **Flask**, and **LangChain**, featuring Tavily web search and a Chroma vector store.

## Project structure

```
multi-agent-project/
├── app/
│   ├── __init__.py   # Flask app factory
│   ├── agents.py     # LangChain agent setup (LLM, tools, vector store)
│   └── routes.py     # Flask routes / API endpoints
├── .env.example      # Example environment variables
├── requirements.txt  # Python dependencies
└── run.py            # Application entry point
```

## Prerequisites

- Python 3.12+

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/ajarvis3/multi-agent-project.git
   cd multi-agent-project
   ```

2. **Create and activate a virtual environment**

   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   # .venv\Scripts\activate   # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   ```bash
   cp .env.example .env
   # Edit .env and fill in your API keys
   ```

   | Variable | Description |
   |---|---|
   | `OPENAI_API_KEY` | OpenAI API key |
   | `TAVILY_API_KEY` | Tavily search API key |
   | `MODEL_NAME` | LLM model name (e.g. `gpt-4o-mini`) |
   | `CHROMA_PERSIST_DIR` | Directory for Chroma vector store persistence |
   | `FLASK_SECRET_KEY` | Flask secret key |

5. **Run the application**

   ```bash
   python run.py
   ```

   The server starts at `http://127.0.0.1:5000`.

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health` | Health check — returns `{"status": "ok"}` |
| `POST` | `/query` | Run the agent against a prompt |

### Example `/query` request

```bash
curl -X POST http://127.0.0.1:5000/query \
  -H "Content-Type: application/json" \
  -d '{"input": "What is the latest news about AI?"}'
```

```json
{"output": "...agent answer..."}
```