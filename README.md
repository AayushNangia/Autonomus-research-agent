# Autonomous Research Agent (LangChain)

An assignment implementation: a **tool-using research agent** that searches the web (DuckDuckGo), pulls encyclopedic context (Wikipedia), and writes a **structured Markdown report**.

## Features

- **LangChain** orchestration with **`create_agent`** (tool-calling loop, ReAct-style reasoning)
- **LLM:** OpenAI (default), Anthropic Claude, xAI Grok, or Together AI (optional)
- **Tools (≥2):**
  - `web_search` — DuckDuckGo web search
  - `wikipedia` — Wikipedia summaries via `WikipediaAPIWrapper`
- **Report sections:** Cover Page, Title, Introduction, Key Findings, Challenges, Future Scope, Conclusion

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate      # macOS/Linux
pip install -r requirements.txt
copy .env.example .env           # Windows: add your API key in .env
```

Set `OPENAI_API_KEY` in `.env`, or set `LLM_PROVIDER=anthropic` and `ANTHROPIC_API_KEY`, or `LLM_PROVIDER=xai` and `XAI_API_KEY`, or `LLM_PROVIDER=together` and `TOGETHER_API_KEY`.

## Run

```bash
python main.py "Impact of AI in Healthcare"
python main.py "Renewable energy policy trends" -o report.md
```

## Sample outputs

Two example reports are in [`sample_outputs/`](sample_outputs/). To **overwrite** them with fresh agent runs (requires API key + network):

```bash
python scripts/regenerate_samples.py
```

## Project layout

| Path | Purpose |
|------|---------|
| `main.py` | CLI entry point |
| `src/tools.py` | Web + Wikipedia tools |
| `src/research_agent.py` | Agent + system prompt for report structure |
| `sample_outputs/` | Two example Markdown reports |

## Requirements checklist (assignment)

| Requirement | How it is met |
|-------------|----------------|
| LangChain | `langchain`, `langchain-community`, `langchain-openai` |
| LLM (OpenAI / Anthropic) | `ChatOpenAI` or `ChatAnthropic`, plus xAI and Together AI support |
| Web search tool | `DuckDuckGoSearchRun` |
| Knowledge tool | `WikipediaQueryRun` |
| Agent (ReAct or similar) | `langchain.agents.create_agent` — multi-step tool use |

## Push to GitHub

1. Create a new empty repository on [GitHub](https://github.com/new) (no README/license if you already have them locally).
2. In this project folder:

```bash
git remote add origin https://github.com/<YOUR_USER>/<YOUR_REPO>.git
git branch -M main
git push -u origin main
```

Use SSH instead of HTTPS if you prefer: `git@github.com:<YOUR_USER>/<YOUR_REPO>.git`
User Input (Topic)
       │
       ▼
┌──────────────────┐
│   ReAct Agent    │
│  (AgentExecutor) │
│                  │
│  Thought → Act   │
│  → Observe →     │
│  Repeat          │
└──────┬───────────┘
       │
       ├──── Tavily Search (Web)
       │
       ├──── Wikipedia (Knowledge)
       │
       ▼
┌──────────────────┐
│  ChatGroq LLM    │
│ (llama3-70b-8192)│
└──────┬───────────┘
       │
       ▼
  Structured Report
  (Display + Save)

  AUTHOR
  Aayush Nangia
