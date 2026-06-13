# Local Code Reviewer & Generator 🔍

A 100% local AI coding assistant powered by Ollama and qwen3-coder:30b. No internet, no API key, no cost — ever.

## What It Does

Paste code → get bugs, suggestions, and improved version.
Paste a problem statement → get working code with explanation.

The model decides which mode based on your input.

## Why Local?

| | Cloud API | This Project |
|---|---|---|
| Cost | Per token | Free forever |
| Privacy | Code sent externally | Stays on your machine |
| Rate limits | Yes | No |
| Internet needed | Yes | No |
| Data sovereignty | No | Yes |

Perfect for proprietary code, sensitive projects, or air-gapped environments.

## Tech Stack

| Component | This Project | Production Equivalent |
|---|---|---|
| LLM | qwen3-coder:30b (local) | Azure OpenAI / AWS Bedrock |
| LLM Runtime | Ollama | vLLM / TGI on private cloud |
| UI | Streamlit | VS Code extension / Internal portal |
| Backend | FastAPI | AWS Lambda / Azure Functions |

## Project Structure

    code-reviewer/
    ├── backend/
    │   ├── main.py       # FastAPI app + endpoints
    │   ├── reviewer.py   # Ollama review + generation logic
    │   └── config.py     # Settings
    ├── frontend/
    │   └── app.py        # Streamlit UI
    └── requirements.txt

## Run Locally

### Prerequisites
- Python 3.10+
- Ollama installed ([ollama.com](https://ollama.com))
- qwen3-coder:30b pulled

### Pull Model
```bash
ollama pull qwen3-coder:30b
```

### Setup
```bash
git clone https://github.com/lordrajesh/code-reviewer.git
cd code-reviewer
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

### Start
```bash
# Terminal 1
cd backend && uvicorn main:app --reload

# Terminal 2
cd frontend && streamlit run app.py
```

## Key Concepts Demonstrated
- **Local LLM inference** — Ollama as drop-in replacement for cloud APIs
- **Air-gapped AI** — fully offline, no external dependencies
- **Dual-mode prompting** — single prompt handles both review and generation
- **Production mapping** — Ollama maps to vLLM/TGI in private cloud deployments