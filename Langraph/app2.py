
import streamlit as st
from iterative_tools import app as graph_app

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="LinkedIn AI Studio",
    page_icon="L",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "result": None,
    "topic": "",
    "run_id": 0,
    "history": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# CUSTOM DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background: #0b1120;
    color: #e5e7eb;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2.2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #0f172a;
    border-right: 1px solid #253047;
}

[data-testid="stSidebar"] h1 {
    font-size: 23px;
    font-weight: 750;
    color: #f8fafc;
}

[data-testid="stSidebar"] p {
    color: #94a3b8;
}

/* Typography */

.hero-title {
    font-size: 36px;
    font-weight: 800;
    letter-spacing: -1.2px;
    color: #f8fafc;
    margin-bottom: 5px;
}

.hero-subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 28px;
}

.section-heading {
    font-size: 19px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 5px;
}

.section-description {
    color: #94a3b8;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Cards */

.dashboard-card {
    background: #131e32;
    border: 1px solid #25334b;
    border-radius: 13px;
    padding: 21px;
    min-height: 115px;
}

.card-label {
    font-size: 12px;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.card-value {
    font-size: 27px;
    font-weight: 750;
    color: #f8fafc;
}

.card-caption {
    font-size: 12px;
    color: #64748b;
    margin-top: 5px;
}

/* Agent cards */

.agent-card {
    background: #131e32;
    border: 1px solid #25334b;
    border-radius: 10px;
    padding: 15px;
    margin-bottom: 10px;
}

.agent-name {
    font-size: 14px;
    color: #f8fafc;
    font-weight: 700;
}

.agent-detail {
    font-size: 12px;
    color: #94a3b8;
    margin-top: 5px;
}

/* Status */

.status-approved {
    display: inline-block;
    background: #123c30;
    color: #4ade80;
    border: 1px solid #166345;
    border-radius: 30px;
    padding: 6px 13px;
    font-size: 12px;
    font-weight: 700;
}

.status-rejected {
    display: inline-block;
    background: #431f2a;
    color: #fca5a5;
    border: 1px solid #7f293c;
    border-radius: 30px;
    padding: 6px 13px;
    font-size: 12px;
    font-weight: 700;
}

/* Input fields */

.stTextArea textarea {
    background: #111c30 !important;
    color: #e2e8f0 !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
    font-size: 14px !important;
    line-height: 1.7 !important;
}

.stTextArea textarea:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 1px #3b82f6 !important;
}

/* Buttons */

.stButton > button,
.stDownloadButton > button {
    border-radius: 9px;
    min-height: 43px;
    font-weight: 650;
    transition: 0.2s ease;
}

.stButton > button[kind="primary"] {
    background: #2563eb;
    border: 1px solid #3b82f6;
    color: white;
}

.stButton > button[kind="primary"]:hover {
    background: #1d4ed8;
    border-color: #60a5fa;
}

/* Tabs */

.stTabs [data-baseweb="tab-list"] {
    gap: 22px;
    border-bottom: 1px solid #25334b;
}

.stTabs [data-baseweb="tab"] {
    color: #94a3b8;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #60a5fa !important;
}

/* Divider */

hr {
    border-color: #25334b;
}

/* Footer */

.footer {
    color: #64748b;
    font-size: 12px;
    text-align: center;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("# LINKEDIN AI")
    st.caption("CONTENT INTELLIGENCE STUDIO")

    st.divider()

    st.markdown("### WORKSPACE")

    st.markdown("Content Generator")
    st.markdown("Generation History")
    st.markdown("AI Review Center")

    st.divider()

    st.markdown("### AI ARCHITECTURE")

    st.markdown("""
    <div class="agent-card">
        <div class="agent-name">Writer Agent</div>
        <div class="agent-detail">
            Gemini 3.5 Flash Lite<br>
            Content generation and rewriting
        </div>
    </div>

    <div class="agent-card">
        <div class="agent-name">Research Tool</div>
        <div class="agent-detail">
            Tavily Search<br>
            Current information retrieval
        </div>
    </div>

    <div class="agent-card">
        <div class="agent-name">Reviewer Agent</div>
        <div class="agent-detail">
            Groq GPT-OSS 120B<br>
            Quality assessment and feedback
        </div>
    </div>

    <div class="agent-card">
        <div class="agent-name">Orchestration Engine</div>
        <div class="agent-detail">
            LangGraph<br>
            Conditional routing and feedback loops
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### CONFIGURATION")

    st.caption("Maximum iterations: 3")
    st.caption("Target content: 150–200 words")
    st.caption("Review mode: Strict")

    st.divider()

    st.caption("LinkedIn AI Studio | v1.0")


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="hero-title">Content Intelligence Studio</div>

<div class="hero-subtitle">
Generate, refine and evaluate professional LinkedIn content
through a multi-agent AI workflow.
</div>
""", unsafe_allow_html=True)


# =========================================================
# GENERATION WORKSPACE
# =========================================================

st.markdown(
    '<div class="section-heading">Create new content</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Describe your topic. Your AI agents will handle drafting, '
    'research when required, and quality evaluation.'
    '</div>',
    unsafe_allow_html=True
)

with st.form("generation_form"):

    topic = st.text_area(
        "CONTENT TOPIC",
        placeholder=(
            "Example: The impact of Agentic AI on modern "
            "software engineering and developer productivity..."
        ),
        height=125
    )

    col1, col2 = st.columns([4, 1])

    with col1:
        st.caption(
            "The system will generate and evaluate your content "
            "using the configured LangGraph workflow."
        )

    with col2:
        generate = st.form_submit_button(
            "Generate Content",
            type="primary",
            use_container_width=True
        )


# =========================================================
# GENERATION EXECUTION
# =========================================================

if generate:

    if not topic.strip():

        st.warning("Please enter a topic before generating.")

    else:

        initial_state = {
            "topic": topic.strip(),
            "messages": [],
            "draft": "",
            "review_feedback": "",
            "is_approved": False,
            "attempt": 0
        }

        try:

            with st.status(
                "Executing AI content workflow...",
                expanded=True
            ) as workflow_status:

                st.write("Initializing LangGraph workflow...")
                st.write("Executing writer and reviewer agents...")
                st.write("Processing conditional feedback loops...")

                result = graph_app.invoke(initial_state)

                workflow_status.update(
                    label="Generation workflow completed",
                    state="complete",
                    expanded=False
                )

            st.session_state.result = result
            st.session_state.topic = topic.strip()
            st.session_state.run_id += 1

            st.session_state.history.insert(
                0,
                {
                    "topic": topic.strip(),
                    "attempt": result.get("attempt", 0),
                    "approved": result.get("is_approved", False),
                    "draft": result.get("draft", "")
                }
            )

            st.success("Content generation completed.")

        except Exception as error:

            st.error(f"Generation failed: {str(error)}")


# =========================================================
# RESULTS DASHBOARD
# =========================================================

if st.session_state.result:

    result = st.session_state.result

    draft = result.get("draft", "")
    approved = result.get("is_approved", False)
    attempts = result.get("attempt", 0)
    feedback = result.get("review_feedback", "")

    word_count = len(draft.split())

    st.divider()

    st.markdown(
        '<div class="section-heading">Generation Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">'
        'Performance summary of the latest generation run.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">Total Attempts</div>
            <div class="card-value">{attempts}</div>
            <div class="card-caption">Maximum 3 iterations</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">Word Count</div>
            <div class="card-value">{word_count}</div>
            <div class="card-caption">Target: 150–200 words</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        status_text = "Approved" if approved else "Rejected"

        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">Review Verdict</div>
            <div class="card-value">{status_text}</div>
            <div class="card-caption">Groq reviewer evaluation</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">Content Status</div>
            <div class="card-value">
                {"Ready" if approved else "Needs Review"}
            </div>
            <div class="card-caption">Latest workflow result</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    if approved:

        st.markdown(
            '<span class="status-approved">'
            'REVIEW APPROVED'
            '</span>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<span class="status-rejected">'
            'NOT APPROVED'
            '</span>',
            unsafe_allow_html=True
        )

    st.write("")

    # =====================================================
    # TABS
    # =====================================================

    tab1, tab2, tab3 = st.tabs([
        "Content Editor",
        "AI Review",
        "Workflow Details"
    ])

    # =====================================================
    # TAB 1 - CONTENT EDITOR
    # =====================================================

    with tab1:

        st.markdown("### Generated LinkedIn Content")

        st.caption(
            f"Topic: {st.session_state.topic}"
        )

        edited_post = st.text_area(
            "Edit your content",
            value=draft,
            height=400,
            key=f"editor_{st.session_state.run_id}"
        )

        edited_word_count = len(edited_post.split())

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Current word count", edited_word_count)

        with col2:
            st.metric(
                "Target range",
                "150–200 words"
            )

        st.progress(
            min(edited_word_count / 200, 1.0)
        )

        st.caption(
            "The progress indicator measures the 200-word target. "
            "Editing this content does not automatically rerun the reviewer."
        )

        st.download_button(
            label="Download Final Content",
            data=edited_post,
            file_name="linkedin_post.txt",
            mime="text/plain",
            use_container_width=True
        )

    # =====================================================
    # TAB 2 - REVIEW CENTER
    # =====================================================

    with tab2:

        st.markdown("### AI Quality Assessment")

        st.caption(
            "Reviewer: Groq GPT-OSS 120B"
        )

        if approved:

            st.success(
                "The reviewer approved the generated content."
            )

        else:

            st.warning(
                "The reviewer did not approve the final draft."
            )

        st.markdown("#### Reviewer Feedback")

        st.markdown(
            f"""
            <div class="dashboard-card">
                {feedback if feedback else "No feedback available."}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("#### Evaluation Criteria")

        criteria = [
            "Strong opening hook",
            "One clear and valuable takeaway",
            "Short and readable paragraphs",
            "Approximately 150–200 words",
            "Engaging closing question or CTA",
            "Professional and human tone",
            "No hashtags"
        ]

        for criterion in criteria:
            st.markdown(f"- {criterion}")

        st.caption(
            "Individual criterion scores are not returned by "
            "the current reviewer implementation."
        )

    # =====================================================
    # TAB 3 - WORKFLOW DETAILS
    # =====================================================

    with tab3:

        st.markdown("### Multi-Agent Architecture")

        st.caption(
            "Execution architecture of the configured LangGraph application."
        )

        stages = [
            ("01", "Writer Agent", "Gemini generates the LinkedIn draft."),
            ("02", "Search Tool", "Tavily retrieves information when requested by the writer."),
            ("03", "Draft Extraction", "The final writer response is extracted."),
            ("04", "Reviewer Agent", "Groq evaluates the generated content."),
            ("05", "Conditional Router", "Approves, stops, or sends feedback for rewriting.")
        ]

        for number, name, description in stages:

            st.markdown(f"""
            <div class="agent-card">
                <div class="agent-name">
                    {number} &nbsp; {name}
                </div>
                <div class="agent-detail">
                    {description}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("#### Execution Summary")

        st.write(f"Topic: {st.session_state.topic}")
        st.write(f"Attempts: {attempts}")
        st.write(f"Approved: {'Yes' if approved else 'No'}")

        st.info(
            "This is an architecture overview, not a live node-by-node "
            "execution trace. The current integration uses graph.invoke()."
        )


# =========================================================
# GENERATION HISTORY
# =========================================================

if st.session_state.history:

    st.divider()

    with st.expander("Previous Generation Runs"):

        for index, item in enumerate(st.session_state.history):

            st.markdown(f"**Run {len(st.session_state.history) - index}**")
            st.write(f"Topic: {item['topic']}")
            st.write(f"Attempts: {item['attempt']}")
            st.write(
                f"Verdict: {'Approved' if item['approved'] else 'Rejected'}"
            )
            st.divider()


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    LINKEDIN AI STUDIO &nbsp; | &nbsp;
    LANGGRAPH &nbsp; | &nbsp;
    GEMINI &nbsp; | &nbsp;
    GROQ &nbsp; | &nbsp;
    TAVILY
    <br><br>
    Multi-Agent Content Intelligence Platform
</div>
""", unsafe_allow_html=True)
