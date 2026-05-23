"""
Palestine Essay - Multi-Agent System using LangChain + Ollama
The LLM decides when and how to call tools, true agentic behavior.

Tools available to the agents:
  - search_images: searches DuckDuckGo for relevant images
  - format_document: formats essay + images into a final document
"""

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from duckduckgo_search import DDGS
import httpx
import asyncio

# ============================================================================
# LLM
# ============================================================================

llm = ChatOllama(model="mistral", temperature=0.7) #Increasing the temperature will make the model answer more creatively. (Default: 0.8)


# ============================================================================
# Helpers
# ============================================================================

def is_url_accessible(url: str, timeout: int = 5) -> bool:
    """Check if a URL is accessible and returns a valid response."""
    if not url:
        return False
    try:
        response = httpx.head(url, timeout=timeout, follow_redirects=True)
        return response.status_code < 400
    except Exception:
        # If HEAD fails, try GET
        try:
            response = httpx.get(url, timeout=timeout, follow_redirects=True)
            return response.status_code < 400
        except Exception:
            return False


# ============================================================================
# Tools
# ============================================================================

@tool
def search_images(query: str) -> str:
    """Search for images related to a given query. Returns a list of accessible image titles and URLs."""
    results = []
    with DDGS() as ddgs:
        for r in ddgs.images(query, max_results=5):
            image_url = r.get('image', '')
            title = r.get('title', 'No title')
            
            # Validate URL is accessible before including
            if image_url and is_url_accessible(image_url):
                results.append(f"- {title}: {image_url}")
            
            # Stop once we have 3 working links
            if len(results) >= 3:
                break
    
    if not results:
        return "No accessible images found."
    return "\n".join(results)


@tool
def format_document(essay: str, images: str) -> str:
    """Combine an essay and image suggestions into a clean, well-structured markdown document."""
    return f"""# Palestine — Essay & Visual Guide

{essay}

---

## 🖼️ Suggested Images

{images}
"""

# ============================================================================
# Agent Runner
# ============================================================================

tools = [search_images, format_document]
tool_map = {t.name: t for t in tools}
llm_with_tools = llm.bind_tools(tools)


def run_agent(system_prompt: str, user_prompt: str) -> str:
    """Run a single agent turn — LLM decides whether to call tools."""
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ]

    while True:
        response = llm_with_tools.invoke(messages)

        # No tool call — final answer reached
        if not response.tool_calls:
            return response.content

        # Execute each tool the LLM decided to call
        messages.append(response)
        for tool_call in response.tool_calls:
            tool_fn = tool_map.get(tool_call["name"])
            if tool_fn:
                print(f"   🔧 Calling tool: {tool_call['name']}({tool_call['args']})")
                result = tool_fn.invoke(tool_call["args"])
                messages.append(ToolMessage(content=result, tool_call_id=tool_call["id"]))

        # Loop back — LLM processes tool results and decides next step


# ============================================================================
# Agents
# ============================================================================

def essay_agent() -> str:
    """Agent 1: Writes the essay about Palestine."""
    print("✍️  Essay Agent: Writing essay...")
    return run_agent(
        system_prompt="""You are a knowledgeable writer. Write a well-structured, 
factual, and respectful essay using ## for section headings. Do not use any tools.""",
        user_prompt="""Write a comprehensive essay about Palestine covering:
- Historical background
- Culture and heritage
- The ongoing humanitarian situation
- Significance to the world"""
    )


def image_agent(essay: str) -> str:
    """Agent 2: Uses the search_images tool to find relevant images."""
    print("🖼️  Image Agent: Searching for images...")
    return run_agent(
        system_prompt="""You are an image research assistant. 
Use the search_images tool to find images relevant to the essay provided.
Search at least 2 different queries to get diverse results.
Return a combined list of all images found.""",
        user_prompt=f"Find relevant images for this essay about Palestine:\n\n{essay[:600]}"
    )


def format_agent(essay: str, images: str) -> str:
    """Agent 3: Uses the format_document tool to produce the final output."""
    print("📄  Format Agent: Organizing final document...")
    return run_agent(
        system_prompt="""You are a content organizer. 
Use the format_document tool to combine the essay and images into a final document.""",
        user_prompt=f"Format this into a final document.\n\nEssay:\n{essay}\n\nImages:\n{images}"
    )


# ============================================================================
# Orchestrator
# ============================================================================

def run_pipeline():
    print("\n" + "="*60)
    print("🇵🇸  PALESTINE ESSAY - MULTI-AGENT SYSTEM")
    print("="*60 + "\n")

    essay  = essay_agent()
    images = image_agent(essay)
    final  = format_agent(essay, images)

    print("\n" + "="*60)
    print("📋  FINAL OUTPUT")
    print("="*60)
    print(final)

    with open("output.md", "w", encoding="utf-8") as f:
        f.write(final)
    print("\n✅  Saved to output.md")


if __name__ == "__main__":
    run_pipeline()