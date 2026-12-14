# ResearchMind — Multi-AI Research Agent

A beginner-friendly Multi-AI Research Agent built with **LangChain**, **OpenAI**, **Tavily**, **FastAPI**, and **Streamlit**.

Given any topic, 4 AI steps work together:
1. **Search Agent** — Searches the web using Tavily.
2. **Reader Agent** — Scrapes the best web page for deeper content.
3. **Writer Chain** — Writes a structured research report.
4. **Critic Chain** — Reviews the report and gives a score & feedback.

---

## Folder Structure

```text
MULTI AI RESEARCH AGENT/
├── api/
│   ├── __init__.py
│   └── main.py          # Simple FastAPI server (/, /health, /research)
├── core/
│   ├── __init__.py
│   ├── tools.py         # Web search (Tavily) & URL scraper tools
│   ├── agents.py        # Search/Reader agents & Writer/Critic chains
│   └── pipeline.py      # Runs all 4 steps in order
├── ui/
│   └── app.py           # Streamlit web UI
├── .env.example         # Example environment variables file
├── .gitignore
├── requirements.txt     # Python dependencies
└── README.md
```

---

## Setup Instructions

### 1. Create a virtual environment & install packages

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Add your API keys

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Then open `.env` and add your keys:

```env
OPENAI_API_KEY=your-openai-api-key-here
TAVILY_API_KEY=your-tavily-api-key-here
```

---

## How to Run

### 1. Run the FastAPI Server

```bash
uvicorn api.main:app --reload
```

Once running, open your browser:
- **Swagger UI (test the API visually):** `http://127.0.0.1:8000/docs`
- **Health Check:** `http://127.0.0.1:8000/health`

#### FastAPI Endpoints

| Method | URL | What it does |
| :--- | :--- | :--- |
| `GET` | `/` | Welcome message |
| `GET` | `/health` | Check if the API server is running |
| `POST` | `/research` | Send a topic and get the research report + critic feedback |

#### Example `POST /research` request

```bash
curl -X POST http://127.0.0.1:8000/research \
  -H "Content-Type: application/json" \
  -d '{"topic": "Quantum computing breakthroughs in 2025"}'
```

---

### 2. Run the Streamlit UI

```bash
streamlit run ui/app.py
```

---

### 3. Run in Terminal (CLI)

```bash
python3 -m core.pipeline
```
