# 🤖 Agentic AI — Intelligent Multi-Agent Systems

<p align="center">
  <b>Building intelligent AI systems that reason, retrieve, collaborate, and take action.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Generative_AI-8A2BE2?style=for-the-badge" />
  <img src="https://img.shields.io/badge/RAG-FF6F00?style=for-the-badge" />
</p>

<p align="center">
  <a href="https://github.com/BhavishyaDaram/Agentic-AI">Repository</a> •
  <a href="#-features">Features</a> •
  <a href="#-getting-started">Getting Started</a> •
  <a href="#-project-structure">Structure</a>
</p>

---

## 🌟 About The Project

**Agentic AI** is a hands-on development repository focused on exploring and building intelligent AI applications using modern agentic AI technologies.

Unlike traditional AI applications that simply respond to user queries, agentic systems can break down tasks, retrieve relevant information, make decisions, and execute multi-step workflows.

This repository explores concepts such as:

- AI Agents and Multi-Agent Systems
- LangGraph-based agent workflows
- Retrieval-Augmented Generation (RAG)
- Conditional Retrieval and Decision Making
- Human-in-the-Loop interactions
- Context-aware AI applications

The goal is to move beyond basic chatbot applications and develop AI systems capable of performing meaningful tasks through structured reasoning and controlled execution.

## ✨ Features

| Feature | Description |
|---|---|
| 🧠 Agentic Workflows | Build intelligent workflows using AI agents. |
| 🔗 LangGraph | Design structured, stateful AI workflows. |
| 📚 RAG | Retrieve relevant information from knowledge sources. |
| 🔀 Conditional Routing | Route execution based on workflow conditions. |
| 👤 Human-in-the-Loop | Enable human feedback and intervention. |
| ⚡ LLM Integration | Integrate Large Language Models into applications. |

## 🏗️ Architecture Overview

A typical agentic workflow follows this execution pattern:

```mermaid
flowchart TD
    A([User Input]) --> B[Input Processing]
    B --> C[Agent / Workflow]
    C --> D{Decision Making}
    D -->|Retrieve Information| E[RAG / Knowledge Retrieval]
    D -->|Continue| F[Agent Execution]
    E --> F
    F --> G{Human Feedback Required?}
    G -->|Yes| H[Human-in-the-Loop]
    H --> F
    G -->|No| I[Final Response]
    I --> J([Output])
```

*Note: This is a conceptual workflow illustrating the repository's agentic AI concepts, not a representation of every implementation.*

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangGraph | Agent orchestration and workflows |
| LangChain | LLM application development |
| Large Language Models | Reasoning and generation |
| Vector Databases | Semantic information retrieval |
| RAG | Knowledge-grounded responses |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Agentic-AI/
│
├── Langraph/
│   ├── app.py
│   ├── conditional_Rag.py
│   ├── academics_handbook.pdf
│   ├── fee_structure.pdf
│   └── ...
│
├── .devcontainer/
├── .gitignore
└── README.md
```

*The structure may evolve as new experiments and applications are added.*

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/BhavishyaDaram/Agentic-AI.git
```

### 2. Navigate to the Project

```bash
cd Agentic-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

Navigate to the relevant project directory and install its dependencies:

```bash
cd Langraph
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the appropriate project directory.

Add the API keys required by your implementation:

```env
GOOGLE_API_KEY=your_api_key
GROQ_API_KEY=your_api_key
TAVILY_API_KEY=your_api_key
```

Only configure the variables required by the particular application.

**Important:** Never upload your `.env` file or expose API keys on GitHub.

### 6. Run the Application

For a Streamlit-based application:

```bash
streamlit run app.py
```

For standalone Python workflows:

```bash
python app.py
```

Use the appropriate entry point for the application you want to execute.

## 🧩 Key Concepts Explored

### 1. Agentic AI
AI systems that can plan tasks, make decisions, use tools, and execute multi-step operations.

### 2. Retrieval-Augmented Generation
Combining information retrieval with LLM generation to produce context-aware responses.

### 3. LangGraph
Building stateful workflows with nodes, edges, conditional transitions, and execution control.

### 4. Human-in-the-Loop
Introducing human approval, feedback, and intervention into AI-driven workflows.

### 5. Conditional RAG
Using conditional logic to determine when information retrieval is necessary, improving the relevance of generated responses.

## 🔮 Future Enhancements

- [ ] Advanced multi-agent collaboration
- [ ] Persistent agent memory
- [ ] Advanced RAG pipelines
- [ ] Vector database integration
- [ ] Tool calling and autonomous task execution
- [ ] Human-in-the-loop workflow improvements
- [ ] FastAPI backend integration
- [ ] React-based frontend
- [ ] Docker containerization
- [ ] Cloud deployment and monitoring

## 🎯 Project Vision

The vision is to continuously experiment with emerging agentic AI technologies and transform individual AI concepts into practical, scalable applications.

This repository serves as a learning and development space for understanding how intelligent agents can solve real-world problems.

## 🤝 Contributing

Suggestions, improvements, and contributions are welcome!

1. Fork this repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a pull request.

## 👩‍💻 Author

**Bhavishya Daram**

Computer Science Engineering Student | AI/ML & Software Development Enthusiast

- GitHub: [@BhavishyaDaram](https://github.com/BhavishyaDaram)

---

<p align="center">
  <b>Building beyond chatbots. Exploring the future of intelligent agents. 🚀</b>
</p>
