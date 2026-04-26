# TaskPilot — Autonomous AI Task Agent

> **Your personal AI pilot that turns natural language into real actions.**

TaskPilot is an autonomous AI agent that accepts plain-English instructions and executes them end-to-end — drafting professional emails, saving files to disk, and planning multi-step goals — without you writing a single line of task logic.

Built on LangGraph's **ReAct** framework, powered by **Groq + Llama 3.3-70b**, and served through a clean **Streamlit** UI.

---

## Demo

https://github.com/user-attachments/assets/9624cdc1-e93d-4800-b756-f0cc0be64c13



---

## Architecture

![Architecture](assets/Architecture.png)

---

## Flowchart

![Flowchart](assets/FlowChart.png)

---

## What it does

Type any task in plain English. TaskPilot figures out which tools to use, calls them in sequence, reasons about the results, and keeps going until the job is done.

**Try these prompts:**

```
Draft an apology email to John about the delayed report and save it to output.txt
```
```
Create a 5-step launch plan for a portfolio website and save it to plan.txt
```
```
Write a professional bio for a software developer named Rahul and save it to bio.txt
```
```
Draft a meeting cancellation email to the team and create a rescheduling plan, save both to meeting.txt
```

The last example is the most impressive — the agent chains two tools automatically in a single run, with no hardcoded logic telling it to do so.

---

## Core concepts — what's actually happening under the hood

This section explains every key concept used in the project, where it appears in the code, and why it matters.

---

### 1. ReAct (Reason + Act) — the agent's brain

**What it is:**
ReAct is a prompting pattern where the LLM alternates between two steps in a loop:
- **Reason** — "What do I need to do next? Which tool should I use?"
- **Act** — Call the tool and observe the result

It keeps repeating this loop until the task is fully complete.

**Where it's used in this project:**
In `agent.py`, `create_react_agent(llm, tools)` sets up the full ReAct loop automatically. LangGraph manages the state machine that drives Reason → Act → Observe → Reason again.

**Why it matters:**
This is what makes the agent feel "smart." Without ReAct, you'd have to hardcode every step. With it, the agent decides dynamically — for example, it figures out on its own that "draft an email AND save it" requires calling two tools in sequence.

---

### 2. LangGraph — agent orchestration

**What it is:**
LangGraph is a framework built on top of LangChain that models agent workflows as a **graph** — nodes are actions (LLM calls, tool calls), and edges are transitions between them. It handles the looping, state management, and error recovery that a raw LLM call cannot do.

**Where it's used in this project:**
`from langgraph.prebuilt import create_react_agent` in `agent.py`. This single function call builds the entire agent graph — input node, LLM reasoning node, tool execution node, and the loop-back edge.

**Why it matters:**
LangGraph is one of the most in-demand frameworks in AI engineering in 2025–26. Using it signals you understand production-grade agent architecture, not just one-off LLM API calls.

---

### 3. LangChain tools — giving the agent hands

**What it is:**
A LangChain `@tool` is a Python function that the LLM is allowed to call. Each tool has a **name**, **input schema**, and a **docstring** — the docstring is literally what the LLM reads to decide when to use it.

**Where it's used in this project:**
In `tools.py`, all three functions (`draft_email`, `save_to_file`, `plan_tasks`) are decorated with `@tool`. The docstrings like `"Draft a professional email and return it."` are the instructions the LLM uses at runtime.

**Why it matters:**
Tool design is a real skill. A poorly written docstring means the agent picks the wrong tool. A well-written one means the agent behaves predictably. This teaches you how LLMs interpret function signatures — directly applicable to function calling in any LLM API.

---

### 4. LLM (Large Language Model) — the reasoning engine

**What it is:**
The LLM is the core intelligence. It reads the user's task, reasons about it, decides which tool to call (and with what arguments), and generates the final response. In this project, the LLM is **Llama 3.3-70b** served via **Groq**.

**Where it's used in this project:**
In `agent.py`: `llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)`. Setting `temperature=0` makes the model deterministic — it picks the most likely tool and argument every time, which is what you want for task execution (not creative writing).

**Why it matters:**
Understanding that LLMs are stateless, that temperature controls randomness, and that the model reads tool docstrings to make decisions — these are the concepts interviewers test when they ask "how does your agent work?"

---

### 5. Groq — ultra-fast inference

**What it is:**
Groq is an inference provider that runs open-source LLMs (like Llama) on custom hardware called LPUs (Language Processing Units). It is significantly faster than OpenAI for equivalent tasks, and has a free tier.

**Where it's used in this project:**
`from langchain_groq import ChatGroq` in `agent.py`. The `GROQ_API_KEY` in `.env` authenticates your requests.

**Why it matters:**
Knowing how to swap inference providers (OpenAI ↔ Groq ↔ Ollama) without changing your agent logic is a practical skill. LangChain's abstraction layer makes this a one-line change — a sign of well-designed, provider-agnostic code.

---

### 6. Streamlit — the UI layer

**What it is:**
Streamlit is a Python library that turns Python scripts into interactive web apps with zero HTML or CSS. You write `st.text_area()`, `st.button()`, `st.spinner()` — Streamlit handles the rest.

**Where it's used in this project:**
`app.py` — the entire UI. `st.spinner("Agent is working...")` gives visual feedback while the agent runs, and `st.text_area("Agent output:")` displays the result.

**Why it matters:**
Being able to wrap a model or agent in a UI quickly is a core skill for ML engineers and AI developers. It turns your Python script into something you can demo to anyone — no terminal required.

---

### 7. Environment variables and `.env` — secrets management

**What it is:**
Instead of hardcoding API keys in source code, you store them in a `.env` file and load them at runtime using `python-dotenv`. The `.env` file is excluded from Git via `.gitignore`.

**Where it's used in this project:**
`load_dotenv()` in `agent.py` loads `GROQ_API_KEY` from `.env` into the environment. The `.env.example` file shows collaborators what keys are needed without exposing real values.

**Why it matters:**
This is standard industry practice. Accidentally committing API keys to GitHub is a common and costly mistake. Demonstrating you use `.env` properly shows professional awareness of security basics.

---

## How the ReAct loop works — step by step

```
User: "Draft an apology email to John and save it to output.txt"
         ↓
[Reason]  LLM: "I need to draft an email first. I'll call draft_email."
         ↓
[Act]     draft_email(recipient="John", subject="Apology", body="...")
         ↓
[Observe] Tool returns the drafted email text
         ↓
[Reason]  LLM: "Now I need to save this. I'll call save_to_file."
         ↓
[Act]     save_to_file(filename="output.txt", content="...")
         ↓
[Observe] Tool returns "Saved to output.txt successfully."
         ↓
[Reason]  LLM: "Both steps are done. Task complete."
         ↓
Final answer shown in Streamlit UI
```

---

## Project structure

```
taskpilot/
├── agent.py           # Core ReAct agent — LLM + tool wiring
├── tools.py           # Tool definitions (@tool decorators)
├── app.py             # Streamlit UI
├── requirements.txt   # All dependencies
├── .env               # Your API key (never commit this)
├── .env.example       # Safe template for collaborators
├── .gitignore         # Excludes .env, venv, __pycache__
├── assets/
│   ├── architecture.png
│   └── flowchart.png
└── README.md
```

---

## Tech stack

| Technology | Role in project |
|---|---|
| LangGraph | ReAct agent loop and state graph |
| LangChain | Tool definitions and LLM abstraction |
| langchain-groq | Groq inference provider integration |
| Groq + Llama 3.3-70b | LLM reasoning and tool selection |
| Streamlit | Interactive web UI |
| python-dotenv | Secure API key loading |
| Python 3.10+ | Core language |

---

## Setup and run locally

**1. Clone the repo**
```bash
git clone https://github.com/rookeiyamomin/taskpilot.git
cd taskpilot
```

**2. Create a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac / Linux
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Add your API key**

Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```

Get a free key at [console.groq.com](https://console.groq.com) — no credit card needed.

**5. Run the app**
```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Resume bullet points

```
• Built an autonomous AI agent using LangGraph's ReAct framework for
  multi-step natural-language task execution

• Designed 3 custom LangChain tools (email drafting, file I/O, task
  planning) integrated with Groq + Llama 3.3-70b for free inference

• Implemented agent state management and tool orchestration without
  hardcoded task logic — agent selects and chains tools dynamically

• Deployed an interactive Streamlit UI with real-time agent reasoning trace
```

---

## Future improvements

- [ ] Add web search tool using Tavily API
- [ ] Add conversation memory so agent remembers past tasks
- [ ] Add calendar scheduling and Slack message tools
- [ ] Deploy to Streamlit Cloud for a live public URL
- [ ] Swap Groq for a local Ollama model for fully offline use

---

## GitHub repo description

```
Autonomous AI agent that executes natural-language tasks using LangGraph's ReAct loop. Drafts emails, saves files, and plans goals — powered by Groq + Llama 3.3. Built with LangChain & Streamlit.
```

---

## Author

**Rukayya Momin** — [GitHub](https://github.com/rookeiyamomin) · [LinkedIn](https://www.linkedin.com/in/rukayya-momin/)

---

## License

MIT — free to use, modify, and share.
