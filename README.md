# PromptForge (StudyMate) — Adaptive AI Prompt Engineering Coach

An interactive, context-aware AI coaching platform built with **Python, FastAPI, LangChain, Google Gemini 2.5 Flash, Pydantic, and React (Vite)** that helps learners master structured prompt engineering through guided analysis, comparative revision feedback, and adaptive skill challenges.

Unlike generic prompt-rewriting tools, **PromptForge** acts as a dedicated AI tutor: it diagnoses strengths and weaknesses, explains *why* each dimension matters, and provides progressive hints so learners build genuine prompt-engineering intuition.

---

## ✨ Key Features

- **10-Dimension Structured Prompt Analysis (`coach/analyzer.py`)**: Evaluates learner prompts across `clarity`, `context`, `specificity`, `task_definition`, `constraints`, `examples`, `output_format`, `audience`, `ambiguity`, and `robustness` using LangChain's `with_structured_output` + Pydantic schemas.
- **Comparative Revision Evaluator (`coach/evaluator.py`)**: Compares an original prompt against the learner's revised version to highlight concrete improvements, remaining gaps, demonstrated skills, and readiness for the next challenge.
- **Adaptive Learner Profiling (`coach/profile.py`)**: Tracks per-skill attempts, success rates, evidence-weighted confidence scores, and skill mastery states (`not_started`, `needs_practice`, `developing`, `strong`) to automatically advance difficulty (`beginner` → `intermediate` → `advanced`).
- **Dynamic Challenge Engine (`coach/challenges.py`)**: Generates realistic, scenario-based prompt-writing missions targeting the learner's weakest dimensions while avoiding repetitive drills.
- **Full-Stack Web UI + Interactive CLI**: Includes a modern **React + Vite** frontend (`frontend/`), a **FastAPI** REST backend (`api.py`), and a terminal coaching loop (`llm.py`).
- **Unit Test Suite**: Automated tests covering prompt analysis, evaluation, learner profile state transitions, challenge generation, and session management (`test_*.py`).

---

## 🏗️ System Architecture

```text
+---------------------------------------------------------------+
|                  React + Vite Frontend (frontend/)            |
+-------------------------------+-------------------------------+
                                | REST JSON (HTTP)
                                v
+---------------------------------------------------------------+
|                    FastAPI Backend (api.py)                   |
|   /sessions  •  /analyze  •  /evaluate  •  /challenge         |
+-------------------------------+-------------------------------+
                                |
                                v
+---------------------------------------------------------------+
|               CoachingSession Manager (coach/session.py)      |
+-------+------------------+--------------------+---------------+
        |                  |                    |
        v                  v                    v
+---------------+  +----------------+  +------------------------+
| PromptAnalyzer|  |PromptEvaluator |  |   ChallengeEngine &    |
| (10 Rubrics)  |  |(Diff & Mastery)|  | LearnerProfile Tracker |
+-------+-------+  +-------+--------+  +-----------+------------+
        \                  |                      /
         \                 |                     /
          v                v                    v
+---------------------------------------------------------------+
|   LangChain + Google Gemini 2.5 Flash (Structured Outputs)    |
+---------------------------------------------------------------+
```

---

## 📁 Repository Structure

```text
studymate-langchain/
├── api.py                  # FastAPI server & REST endpoints
├── llm.py                  # Gemini 2.5 Flash client & CLI coaching mode
├── memory.py               # Conversation memory management
├── prompts.py              # Core system instructions
├── coach/
│   ├── analyzer.py         # Structured 10-dimension prompt analyzer
│   ├── evaluator.py        # Original-vs-revised prompt evaluator
│   ├── challenges.py       # Adaptive scenario challenge generator
│   ├── profile.py          # Evidence-weighted skill confidence tracker
│   └── session.py          # Stateful coaching session orchestrator
├── frontend/               # React + Vite interactive web application
├── test_analyzer.py        # Analyzer unit tests
├── test_evaluator.py       # Evaluator unit tests
├── test_challenges.py      # Challenge generator unit tests
├── test_profile.py         # Learner profile progression unit tests
├── test_session.py         # End-to-end coaching session tests
└── requirements.txt        # Python dependencies
```

---

## 🚀 Quick Start

### 1. Backend Setup

```bash
# Clone the repository
git clone https://github.com/Mohit17Mak/studymate-langchain.git
cd studymate-langchain

# Create & activate virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Start the FastAPI server:

```bash
uvicorn api:app --reload --port 8000
```

### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

### 3. Run Unit Tests

```bash
pytest
```

---

## 🔌 Core API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Service health check |
| `POST` | `/sessions` | Initialize a new stateful coaching session |
| `POST` | `/analyze` | Analyze a prompt and return structured rubric feedback + hints |
| `POST` | `/evaluate` | Compare original vs. revised prompt and update learner profile |
| `POST` | `/challenge` | Generate an adaptive challenge targeting weak prompt dimensions |
| `GET` | `/profile/{session_id}` | Retrieve current skill confidence, mastery status, and progress |
| `DELETE` | `/sessions/{session_id}` | Clear and remove an active coaching session |
