"""Tool-calling research agent (ReAct-style) using LangChain agents + tools."""

from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI

from src.tools import build_tools

load_dotenv()


def _message_content_to_str(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(str(block.get("text", "")))
            elif isinstance(block, str):
                parts.append(block)
        return "\n".join(parts)
    return str(content)

SYSTEM_PROMPT = """You are an autonomous research assistant. You MUST use your tools to gather information:
- Use web_search for current developments, news, and diverse sources.
- Use wikipedia for definitions, history, and encyclopedic context.

After sufficient research (multiple tool calls as needed), produce ONE final answer that is a structured report.

The report MUST use EXACTLY these Markdown sections in this order (with # for main title and ## for subsections):

# [Descriptive Title for the Topic]

## Cover Page
- **Topic:** <topic>
- **Generated:** <brief note that this is AI-assisted research; no need for real date unless you infer from tools>
- **Sources:** Summarize that findings combine web search and Wikipedia as used in this session.

## Introduction
2–4 paragraphs: scope, why the topic matters, what the report covers.

## Key Findings
Bullet or numbered list of the most important insights with brief explanations. Cite general source types (e.g. "recent industry reporting", "Wikipedia overview") where relevant—do not invent specific URLs.

## Challenges
Risks, limitations, ethical issues, adoption barriers, or open problems.

## Future Scope
Trends, research directions, policy or technology outlook.

## Conclusion
Short synthesis and actionable takeaways.

Be accurate; if tools return little data, say so and still structure the report clearly. Write in clear academic-neutral prose."""


def _get_llm() -> BaseChatModel:
    """OpenAI (default), Anthropic, xAI, or Together AI via LLM_PROVIDER."""
    provider = os.getenv("LLM_PROVIDER", "openai").strip().lower()
    if provider == "anthropic":
        from langchain_anthropic import ChatAnthropic

        key = os.getenv("ANTHROPIC_API_KEY")
        if not key:
            raise RuntimeError(
                "LLM_PROVIDER=anthropic but ANTHROPIC_API_KEY is not set. "
                "Copy .env.example to .env and add your key."
            )
        model = os.getenv("ANTHROPIC_MODEL", "claude-3-5-haiku-20241022")
        return ChatAnthropic(model=model, temperature=0.2, api_key=key)
    elif provider == "xai":
        key = os.getenv("XAI_API_KEY")
        if not key:
            raise RuntimeError(
                "LLM_PROVIDER=xai but XAI_API_KEY is not set. "
                "Copy .env.example to .env and add your key."
            )
        model = os.getenv("XAI_MODEL", "grok-beta")
        return ChatOpenAI(model=model, base_url="https://api.x.ai/v1", api_key=key, temperature=0.2)
    elif provider == "together":
        key = os.getenv("TOGETHER_API_KEY")
        if not key:
            raise RuntimeError(
                "LLM_PROVIDER=together but TOGETHER_API_KEY is not set. "
                "Copy .env.example to .env and add your key."
            )
        model = os.getenv("TOGETHER_MODEL", "grok-1")
        return ChatOpenAI(model=model, base_url="https://api.together.xyz/v1", api_key=key, temperature=0.2)
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not set (or use LLM_PROVIDER=anthropic, xai, or together). "
            "Copy .env.example to .env and add your key."
        )
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    return ChatOpenAI(model=model, temperature=0.2, api_key=api_key)


def build_agent():
    llm = _get_llm()
    tools = build_tools()
    return create_agent(
        llm,
        tools,
        system_prompt=SYSTEM_PROMPT,
    )


def run_research(topic: str) -> dict[str, Any]:
    """Run the ReAct agent and return messages plus final text."""
    agent = build_agent()
    user_text = (
        f'Research the topic: "{topic}". '
        "Use tools, then output the full report in the required Markdown structure."
    )
    result = agent.invoke({"messages": [HumanMessage(content=user_text)]})
    messages = result.get("messages", [])
    final = ""
    for m in reversed(messages):
        if not isinstance(m, AIMessage):
            continue
        if m.tool_calls:
            continue
        text = _message_content_to_str(m.content).strip()
        if text:
            final = text
            break
    if not final:
        for m in reversed(messages):
            if isinstance(m, AIMessage) and m.content:
                final = _message_content_to_str(m.content).strip()
                break
    if not final and messages:
        final = _message_content_to_str(messages[-1].content)
    return {"topic": topic, "messages": messages, "report": final}


def extract_report(result: dict[str, Any]) -> str:
    return result.get("report") or ""
