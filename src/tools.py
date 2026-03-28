"""LangChain tools: web search (DuckDuckGo) and Wikipedia knowledge."""

from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities.wikipedia import WikipediaAPIWrapper


def build_tools() -> list:
    web = DuckDuckGoSearchRun(
        name="web_search",
        description=(
            "Search the public web for recent articles, news, and facts about a topic. "
            "Use for up-to-date information, statistics, and multiple perspectives."
        ),
    )
    wiki = WikipediaQueryRun(
        name="wikipedia",
        description=(
            "Look up encyclopedic summaries and established definitions from Wikipedia. "
            "Use for background, terminology, and well-known facts."
        ),
        api_wrapper=WikipediaAPIWrapper(top_k_results=3, doc_content_chars_max=4000),
    )
    return [web, wiki]
