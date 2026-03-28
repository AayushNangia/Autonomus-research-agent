# Autonomous Research Agent (LangChain)

An assignment implementation: a **tool-using research agent** that searches the web (DuckDuckGo), pulls encyclopedic context (Wikipedia), and writes a **structured Markdown report**.

## Features

- **LangChain** orchestration with **`create_agent`** (tool-calling loop, ReAct-style reasoning)
- **LLM:** OpenAI (default) or Anthropic Claude (optional)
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

Set `OPENAI_API_KEY` in `.env`, or set `LLM_PROVIDER=anthropic` and `ANTHROPIC_API_KEY`.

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
| LLM (OpenAI / Anthropic) | `ChatOpenAI` or `ChatAnthropic` via `LLM_PROVIDER` |
| Web search tool | `DuckDuckGoSearchRun` |
| Knowledge tool | `WikipediaQueryRun` |
| Agent (ReAct or similar) | `langchain.agents.create_agent` — multi-step tool use |
