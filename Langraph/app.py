
import os
import streamlit as st

from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CampusAI | College Assistant",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM UI DESIGN
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #e5e7eb;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111a31, #0c1224);
    border-right: 1px solid rgba(148,163,184,0.12);
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #182747, #29235c, #192b4b);
    border: 1px solid rgba(148,163,184,0.2);
    border-radius: 24px;
    padding: 38px;
    margin-bottom: 30px;
    box-shadow: 0 15px 45px rgba(0,0,0,0.2);
}

.hero-tag {
    display: inline-block;
    background: rgba(129,140,248,0.18);
    color: #c4b5fd;
    padding: 7px 14px;
    border-radius: 30px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
    margin: 20px 0 10px;
}

.hero p {
    color: #cbd5e1;
    font-size: 15px;
    line-height: 1.8;
}

/* SECTION HEADINGS */

.section-heading {
    font-size: 20px;
    font-weight: 700;
    color: #f1f5f9;
    margin: 28px 0 16px;
}

/* FEATURE CARDS */

.feature-card {
    background: linear-gradient(145deg, #1e2946, #141d34);
    border: 1px solid rgba(148,163,184,0.16);
    border-radius: 18px;
    padding: 23px;
    min-height: 155px;
    transition: 0.25s ease;
}

.feature-card:hover {
    border-color: #818cf8;
    transform: translateY(-4px);
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 15px;
}

.feature-title {
    font-size: 16px;
    font-weight: 700;
    color: #f8fafc;
}

.feature-description {
    font-size: 12px;
    color: #94a3b8;
    margin-top: 8px;
    line-height: 1.6;
}

/* BUTTONS */

.stButton > button {
    border-radius: 12px;
    border: 1px solid rgba(129,140,248,0.3);
    background: #1e2946;
    color: #e2e8f0;
    font-weight: 600;
    min-height: 45px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #373477;
    color: white;
    border-color: #818cf8;
}

/* CHAT */

div[data-testid="stChatMessage"] {
    background: rgba(22,32,55,0.85);
    border: 1px solid rgba(148,163,184,0.12);
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 15px;
}

div[data-testid="stChatInput"] {
    border: 1px solid rgba(129,140,248,0.4);
    border-radius: 18px;
    background: #151e34;
}

div[data-testid="stChatInput"] textarea {
    color: white;
}

/* CATEGORY BADGES */

.badge {
    display: inline-block;
    padding: 5px 12px;
    border-radius: 30px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 0.8px;
    margin-bottom: 12px;
}

.academic {
    color: #93c5fd;
    background: rgba(59,130,246,0.15);
}

.fee {
    color: #fcd34d;
    background: rgba(245,158,11,0.15);
}

.general {
    color: #86efac;
    background: rgba(34,197,94,0.15);
}

/* SIDEBAR STATUS */

.status-box {
    background: rgba(30,41,70,0.8);
    padding: 14px;
    border: 1px solid rgba(148,163,184,0.15);
    border-radius: 13px;
    margin: 10px 0;
    font-size: 13px;
}

.muted {
    color: #94a3b8;
    font-size: 12px;
}

hr {
    border-color: rgba(148,163,184,0.15);
}

/* METRICS */

[data-testid="stMetric"] {
    background: #17213a;
    padding: 14px;
    border-radius: 12px;
    border: 1px solid rgba(148,163,184,0.12);
}

[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

[data-testid="stMetricValue"] {
    color: #c4b5fd;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# RAG RESOURCES
# =========================================================

@st.cache_resource(show_spinner="Building college knowledge base...")
def load_resources():

    try:
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={"local_files_only": True}
        )
    except Exception:
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def build_retriever(pdf_path):

        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"Missing PDF: {pdf_path}")

        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(documents)

        vectorstore = FAISS.from_documents(
            chunks,
            embeddings
        )

        return vectorstore.as_retriever(
            search_kwargs={"k": 4}
        )

    academic_retriever = build_retriever(
        "academics_handbook.pdf"
    )

    fee_retriever = build_retriever(
        "fee_structure.pdf"
    )

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.4
    )

    return academic_retriever, fee_retriever, llm


# =========================================================
# LANGGRAPH STATE
# =========================================================

class State(TypedDict):

    programme: str
    messages: Annotated[list, add_messages]
    query_type: str
    retrieved_context: str


# =========================================================
# LANGGRAPH NODES
# =========================================================

def classifier_node(state: State):

    query = state["messages"][-1].content

    prompt = f"""
    Classify the student query into exactly one category:

    academic, fee, or general.

    Academic:
    Attendance, exams, grading, credits, promotion,
    course structure, training, degree requirements.

    Fee:
    Tuition, payments, refunds, late charges,
    scholarships and financial topics.

    General:
    Greetings, casual conversations and unrelated topics.

    Query: {query}

    Return only one word.
    """

    response = llm.invoke(prompt)
    category = response.content.strip().lower()

    if "academic" in category:
        category = "academic"
    elif "fee" in category:
        category = "fee"
    else:
        category = "general"

    return {"query_type": category}


def academic_rag_node(state: State):

    query = state["messages"][-1].content
    docs = academic_retriever.invoke(query)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    return {"retrieved_context": context}


def fee_rag_node(state: State):

    query = state["messages"][-1].content
    docs = fee_retriever.invoke(query)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    return {"retrieved_context": context}


def general_node(state: State):

    return {
        "retrieved_context": "NO_RETRIEVAL_NEEDED"
    }


def response_node(state: State):

    query = state["messages"][-1].content
    programme = state.get("programme", "Unknown")
    context = state["retrieved_context"]

    if context == "NO_RETRIEVAL_NEEDED":

        prompt = f"""
        You are CampusAI, a friendly and intelligent
        college assistant.

        The student belongs to {programme}.

        Answer naturally and clearly:

        {query}
        """

    else:

        prompt = f"""
        You are CampusAI, an intelligent college assistant.

        Student programme: {programme}

        Use ONLY the following official college document
        context to answer academic or fee-related questions.

        If the answer is not present in the context,
        clearly say that the information is not available
        in the provided documents.

        Context:
        {context}

        Question:
        {query}

        Give a structured, accurate and student-friendly answer.
        """

    response = llm.invoke(prompt)

    return {
        "messages": [
            ("ai", response.content.strip())
        ]
    }


# =========================================================
# GRAPH ROUTING
# =========================================================

def route_query(state: State):

    category = state["query_type"]

    if category == "academic":
        return "academic_rag"

    if category == "fee":
        return "fee_rag"

    return "general"


# =========================================================
# BUILD GRAPH
# =========================================================

@st.cache_resource(show_spinner=False)
def build_graph():

    graph = StateGraph(State)

    graph.add_node("classifier", classifier_node)
    graph.add_node("academic_rag", academic_rag_node)
    graph.add_node("fee_rag", fee_rag_node)
    graph.add_node("general", general_node)
    graph.add_node("response", response_node)

    graph.add_edge(START, "classifier")

    graph.add_conditional_edges(
        "classifier",
        route_query
    )

    graph.add_edge("academic_rag", "response")
    graph.add_edge("fee_rag", "response")
    graph.add_edge("general", "response")

    graph.add_edge("response", END)

    return graph.compile()


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "lc_messages" not in st.session_state:
    st.session_state.lc_messages = []

if "pending_query" not in st.session_state:
    st.session_state.pending_query = None

if "query_count" not in st.session_state:
    st.session_state.query_count = 0


# =========================================================
# BACKEND INITIALIZATION
# =========================================================

if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY is missing. Check your .env file.")
    st.stop()

try:

    academic_retriever, fee_retriever, llm = load_resources()
    app = build_graph()

except Exception as error:

    st.error(f"Unable to initialize CampusAI: {error}")
    st.stop()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""<div class="hero-container">
<span class="hero-tag">✦  AI-POWERED CAMPUS COMPANION</span>
<h1>Welcome to CampusAI</h1>
<p>Your college journey, simplified.<br>Get instant answers about academics, fees, examinations and everything campus-related.</p>
</div>""", unsafe_allow_html=True)

    st.divider()

    st.markdown("### Student Profile")

    student_programme = st.selectbox(
        "Select your programme",
        ["BCA", "BBA", "B.Com (H)"]
    )

    st.markdown(
        f"""<div class="status-box">Student Profile<br><b>{student_programme}</b></div>""",
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Knowledge Base")

    st.markdown("""<div class="status-box"><span style="color:#4ade80;">●</span> Academic Handbook<br><span class="muted">PDF + FAISS Retrieval</span></div>
<div class="status-box"><span style="color:#4ade80;">●</span> Fee Structure<br><span class="muted">PDF + FAISS Retrieval</span></div>
<div class="status-box"><span style="color:#4ade80;">●</span> General AI<br><span class="muted">Groq LLM</span></div>""", unsafe_allow_html=True)

    st.divider()

    st.markdown("### Session Overview")

    st.metric(
        "Questions Asked",
        st.session_state.query_count
    )

    st.metric(
        "Messages",
        len(st.session_state.messages)
    )

    st.divider()

    if st.button("＋ New Conversation", use_container_width=True):

        st.session_state.messages = []
        st.session_state.lc_messages = []
        st.session_state.query_count = 0
        st.session_state.pending_query = None

        st.rerun()

    st.markdown(
        """<div class="muted" style="text-align:center;margin-top:25px;">Powered by LangGraph · RAG · Groq</div>""",
        unsafe_allow_html=True
    )


# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""<div class="hero">
<span class="hero-tag">✦  AI-POWERED CAMPUS COMPANION</span>
<h1>Welcome to CampusAI</h1>
<p>Your college journey, simplified.<br>Get instant answers about academics, fees, examinations and everything campus-related.</p>
</div>""", unsafe_allow_html=True)


# =========================================================
# FEATURE CARDS
# =========================================================

if not st.session_state.messages:

    st.markdown(
        '<div class="section-heading">Explore what I can do</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    features = [
        (
            col1,
            "Academic Support",
            "Attendance, examinations, credits and academic regulations."
        ),
        (
            col2,
            "Fee Assistance",
            "Tuition fees, payments, refunds and scholarships."
        ),
        (
            col3,
            "AI Assistant",
            "Ask questions and get intelligent explanations."
        )
    ]

    for col, title, description in features:

        with col:

            st.markdown(
                f"""<div class="feature-card">
<div class="feature-title">{title}</div>
<div class="feature-description">{description}</div>
</div>""",
                unsafe_allow_html=True
            )

    st.markdown(
        '<div class="section-heading">Try asking something</div>',
        unsafe_allow_html=True
    )

    prompt_col1, prompt_col2 = st.columns(2)

    with prompt_col1:

        if st.button(
            "Attendance requirements",
            use_container_width=True
        ):
            st.session_state.pending_query = (
                "What is the attendance requirement?"
            )
            st.rerun()

        if st.button(
            "Examination regulations",
            use_container_width=True
        ):
            st.session_state.pending_query = (
                "Explain the examination regulations."
            )
            st.rerun()

    with prompt_col2:

        if st.button(
            "College fee structure",
            use_container_width=True
        ):
            st.session_state.pending_query = (
                "Explain the fee structure."
            )
            st.rerun()

        if st.button(
            "Scholarship options",
            use_container_width=True
        ):
            st.session_state.pending_query = (
                "What are the scholarship options?"
            )
            st.rerun()


# =========================================================
# CHAT HISTORY
# =========================================================

else:

    st.markdown(
        '<div class="section-heading">Your Conversation</div>',
        unsafe_allow_html=True
    )

    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):

            if msg["role"] == "assistant" and msg.get("query_type"):

                category = msg["query_type"]

                st.markdown(
                    f'<span class="badge {category}">'
                    f'{category.upper()}'
                    '</span>',
                    unsafe_allow_html=True
                )

            st.markdown(msg["content"])


# =========================================================
# CHAT INPUT AND RESPONSE
# =========================================================

user_query = st.chat_input(
    "Ask CampusAI anything about your college..."
)

query = user_query or st.session_state.pending_query

if query:

    st.session_state.pending_query = None

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    st.session_state.lc_messages.append(
        ("human", query)
    )

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):

        with st.spinner("CampusAI is thinking..."):

            try:

                result = app.invoke({
                    "programme": student_programme,
                    "messages": st.session_state.lc_messages
                })

                ai_response = result["messages"][-1].content

                query_type = result.get(
                    "query_type",
                    "general"
                )

                st.markdown(
                    f'<span class="badge {query_type}">'
                    f'{query_type.upper()}'
                    '</span>',
                    unsafe_allow_html=True
                )

                st.markdown(ai_response)

                st.session_state.lc_messages = result["messages"]

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_response,
                    "query_type": query_type
                })

                st.session_state.query_count += 1

            except Exception as error:

                st.error(f"Something went wrong: {error}")

                st.session_state.lc_messages.pop()
                st.session_state.messages.pop()

    st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.markdown("""<hr>
<div style="text-align:center;color:#64748b;font-size:12px;padding:15px 0;">
CampusAI · Intelligent Student Assistance<br>
Built with LangGraph · FAISS · HuggingFace · Groq
</div>""", unsafe_allow_html=True)
