# 🇵🇸 Palestine Essay — Multi-Agent System

A multi-agent AI pipeline built with **LangChain** and **Ollama** that automatically writes an essay about Palestine, finds relevant images, and organizes everything into a clean formatted document.

---

## How It Works

Three specialized agents run in sequence:

| Agent | Role |
|---|---|
| **Essay Agent** | Writes a structured, factual essay about Palestine with clear sections |
| **Image Agent** | Generates search queries from the essay and fetches relevant images via DuckDuckGo |
| **Format Agent** | Combines the essay and images into a clean, well-organized final document |

The final output is printed to the terminal and saved as `output.md`.

---

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com) installed

---

## Setup (First Time Only)

Double-click `setup.bat`. It will:

1. Check Python and Ollama are installed
2. Create a `.venv` virtual environment
3. Install all dependencies
4. Pull the Mistral model

---

## Running the Agent

```bash
.venv\Scripts\activate
python agent.py
```

The pipeline runs automatically — no user input needed. When finished, results are saved to `output.md`.

---

## Project Structure

```
agent.py          — 3-agent pipeline (essay, image, format)
requirements.txt  — Python dependencies
setup.bat         — One-click setup script
output.md         — Generated output (created after first run)
```

---

## Troubleshooting

- If Ollama isn't running, start it: `ollama serve`
- If the model is missing: `ollama pull mistral`
- Always activate the env first: `.venv\Scripts\activate`
