
import os
from typing import TypedDict, Annotated

from dotenv import load_dotenv

from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch


# =====================================================
# 1. ENVIRONMENT
# =====================================================

load_dotenv()

google_api_key = (
    os.getenv("GOOGLE_API_KEY")
    or os.getenv("GEMINI_API_KEY")
    or os.getenv("Gemini_API_KEY")
)

tavily_api_key = (
    os.getenv("TAVILY_API_KEY")
    or os.getenv("Tavily_API_KEY")
)

if not google_api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env")

if not tavily_api_key:
    raise ValueError("TAVILY_API_KEY not found in .env")

os.environ["TAVILY_API_KEY"] = tavily_api_key


# =====================================================
# 2. TOOLS
# =====================================================

search_tool = TavilySearch(max_results=3)
tools = [search_tool]

tool_node = ToolNode(tools)


# =====================================================
# 3. WRITER LLM
# =====================================================

writer_llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7,
    api_key=google_api_key
)

writer_llm_with_tools = writer_llm.bind_tools(tools)


# =====================================================
# 4. STATE
# =====================================================

class State(TypedDict):
    topic: str
    messages: Annotated[list, add_messages]
    draft: str
    review_feedback: str
    is_approved: bool
    attempt: int


# =====================================================
# 5. WRITER PROMPT
# =====================================================

WRITER_SYSTEM_PROMPT = (
    "You are an expert LinkedIn content writer. "
    "Write engaging, professional LinkedIn posts. "
    "If the topic requires current information, statistics, "
    "or trends, use the Tavily search tool before writing. "
    "If you receive feedback on a previous draft, address "
    "every point carefully. "
    "Rules: strong hook in the first line, one clear takeaway, "
    "short paragraphs, approximately 150-200 words, "
    "end with an engaging question or CTA. "
    "Do not use hashtags."
)


# =====================================================
# 6. WRITER NODE
# =====================================================

def writer_node(state: State) -> dict:

    existing_messages = state.get("messages", [])

    # Continue after Tavily tool execution
    if existing_messages and getattr(
        existing_messages[-1], "type", None
    ) == "tool":

        response = writer_llm_with_tools.invoke(
            [
                ("system", WRITER_SYSTEM_PROMPT),
                *existing_messages
            ]
        )

        return {"messages": [response]}

    attempt = state.get("attempt", 0) + 1
    topic = state["topic"]
    feedback = state.get("review_feedback", "")

    print(f"\n[Attempt {attempt}] Gemini is writing...")

    if attempt == 1:

        user_message = (
            f"Write a LinkedIn post about: {topic}. "
            "Use Tavily search if current information is required."
        )

    else:

        user_message = (
            f"Your previous draft about '{topic}' was rejected.\n\n"
            f"Human reviewer feedback:\n{feedback}\n\n"
            "Write a completely improved LinkedIn post addressing "
            "all the feedback."
        )

    response = writer_llm_with_tools.invoke(
        [
            ("system", WRITER_SYSTEM_PROMPT),
            *existing_messages,
            ("human", user_message)
        ]
    )

    return {
        "messages": [
            ("human", user_message),
            response
        ],
        "attempt": attempt
    }


# =====================================================
# 7. TOOL ROUTER
# =====================================================

def should_use_tool(state: State):

    last_message = state["messages"][-1]

    if getattr(last_message, "tool_calls", None):
        return "tools"

    return "extract_draft"


# =====================================================
# 8. EXTRACT DRAFT
# =====================================================

def extract_draft_node(state: State) -> dict:

    content = state["messages"][-1].content

    if isinstance(content, list):

        draft = "".join(
            block.get("text", "")
            if isinstance(block, dict)
            else str(block)
            for block in content
        ).strip()

    else:
        draft = str(content).strip()

    print("\n[Draft generated successfully]")

    return {"draft": draft}


# =====================================================
# 9. HUMAN REVIEW NODE
# =====================================================

def human_review_node(state: State) -> dict:

    print(f"\n[Human Review - Attempt {state['attempt']}]")

    human_response = interrupt({
        "draft": state["draft"],
        "attempt": state["attempt"],
        "instruction": (
            "Type 'approved' to accept, "
            "or provide feedback for rewriting."
        )
    })

    response = str(human_response).strip()

    if response.lower() in [
        "approved", "approve", "yes", "ok", "good"
    ]:

        return {
            "is_approved": True,
            "review_feedback": "Approved by human."
        }

    return {
        "is_approved": False,
        "review_feedback": response
    }


# =====================================================
# 10. CONDITIONAL ROUTER
# =====================================================

def should_stop_looping(state: State):

    if state["is_approved"]:
        print("\n[Post approved by human]")
        return END

    if state["attempt"] >= 3:
        print("\n[Maximum 3 attempts reached]")
        return END

    print("\n[Feedback received. Sending back to Gemini...]")

    return "writer"


# =====================================================
# 11. BUILD LANGGRAPH
# =====================================================

graph = StateGraph(State)

graph.add_node("writer", writer_node)
graph.add_node("tools", tool_node)
graph.add_node("extract_draft", extract_draft_node)
graph.add_node("human_review", human_review_node)

graph.add_edge(START, "writer")

graph.add_conditional_edges(
    "writer",
    should_use_tool,
    {
        "tools": "tools",
        "extract_draft": "extract_draft"
    }
)

graph.add_edge("tools", "writer")
graph.add_edge("extract_draft", "human_review")

graph.add_conditional_edges(
    "human_review",
    should_stop_looping,
    {
        "writer": "writer",
        END: END
    }
)


# =====================================================
# 12. COMPILE
# =====================================================

checkpointer = MemorySaver()

app = graph.compile(checkpointer=checkpointer)


# =====================================================
# 13. TERMINAL EXECUTION
# =====================================================

if __name__ == "__main__":

    print("\n" + "=" * 60)
    print("       LINKEDIN AI WRITER - HUMAN IN THE LOOP")
    print("=" * 60)

    topic = input("\nEnter your LinkedIn post topic:\n> ").strip()

    if not topic:
        print("No topic provided.")
        raise SystemExit

    config = {
        "configurable": {
            "thread_id": "linkedin_session_1"
        }
    }

    initial_state = {
        "topic": topic,
        "messages": [],
        "draft": "",
        "review_feedback": "",
        "is_approved": False,
        "attempt": 0
    }

    print("\nStarting generation...\n")

    result = app.invoke(initial_state, config=config)

    while result.get("__interrupt__"):

        interrupt_data = result["__interrupt__"][0].value

        print("\n" + "=" * 60)
        print(f"LINKEDIN DRAFT - ATTEMPT {interrupt_data['attempt']}")
        print("=" * 60)

        print(interrupt_data["draft"])

        print("\n" + "-" * 60)
        print("HUMAN REVIEW")
        print("-" * 60)

        print("\nType 'approved' to accept.")
        print("Otherwise, enter your feedback to request a rewrite.")

        human_input = input("\nYour response:\n> ").strip()

        if not human_input:
            print("Please enter approval or feedback.")
            continue

        result = app.invoke(
            Command(resume=human_input),
            config=config
        )

    print("\n" + "=" * 60)
    print("FINAL LINKEDIN POST")
    print("=" * 60)

    print(result["draft"])

    print("\n" + "=" * 60)
    print("GENERATION SUMMARY")
    print("=" * 60)

    print("Total attempts:", result["attempt"])
    print("Approved by human:", result["is_approved"])

    print("=" * 60)
