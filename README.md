# 🦜 SQL Chat Assistant

An AI-powered SQL chatbot built using LangChain, Groq, Streamlit, and SQLite/MySQL that converts natural language into SQL queries and provides intelligent database insights.

## 🚀 Live Demo

[SQL Chat Assistant Live Demo](https://huggingface.co/spaces/Aryan2301/langchain-sql-chatbot)

---

# Features

- Natural Language to SQL Conversion
- Chat with SQLite Databases
- Connect Your Own MySQL Database
- AI-Powered SQL Agent using LangChain
- Groq LLM Integration
- Streamlit Chat Interface
- Modular Production-Ready Architecture
- Environment Variable Support
- Hugging Face Deployment Ready
- Secure Read-Only SQLite Access

---

# Tech Stack

- Python
- Streamlit
- LangChain
- LangChain Community
- Groq
- SQLite
- MySQL
- SQLAlchemy
- Hugging Face Spaces

---

# Project Architecture

```bash
.
├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
├── student.db
│
├── data/
│   └── create_database.py
│
├── src/
│   ├── __init__.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── database/
│   │   └── db.py
│   │
│   ├── llm/
│   │   └── groq_llm.py
│   │
│   ├── agents/
│   │   └── sql_agent.py
│   │
│   ├── ui/
│   │   ├── sidebar.py
│   │   └── chat_ui.py
│   │
│   ├── utils/
│   │   └── session.py
│   │
│   └── constants/
│       └── constants.py
```

---

# How It Works

```text
User Question
      ↓
LangChain SQL Agent
      ↓
LLM Generates SQL Query
      ↓
SQLAlchemy Executes Query
      ↓
Database Returns Results
      ↓
LLM Generates Final Response
```

---

# Supported Databases

- SQLite
- MySQL

---

# Example Queries

```text
Show top 5 students by marks

List students from Delhi

How many students are in Data Science?

Show average marks by class

Find students with attendance above 90%

Show all female students in Machine Learning
```

---

# Local Setup

## 1. Clone Repository

```bash
git clone https://github.com/your-username/langchain-sql-chatbot.git

cd langchain-sql-chatbot
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create `.env`

```env
GROQ_API_KEY=your_groq_api_key
```

---

## 5. Run Application

```bash
streamlit run app.py
```

---

# Hugging Face Deployment

## Create Hugging Face Space

- SDK → Streamlit
- Python Version → 3.11

---

## Add Secret

Go To:

```text
Settings → Secrets
```

Add:

```text
Key: GROQ_API_KEY
Value: your_actual_groq_api_key
```

---

## Upload Project Files

Upload:
- app.py
- requirements.txt
- Dockerfile
- README.md
- student.db
- src/
- data/

---

# Environment Variables

| Variable | Description |
|---|---|
| GROQ_API_KEY | Groq API Key |

---

# Requirements

- Python 3.11+
- Groq API Key

---

# Future Improvements

- LangGraph Integration
- Query Memory
- SQL Query Visualization
- Multi-Database Support
- Authentication System
- Query History
- CSV Upload Support
- Charts and Analytics
- Agentic AI Workflow

---

# References

LangChain provides modern agent tooling and SQL integrations for building intelligent database assistants. :contentReference[oaicite:1]{index=1}

---

# License

MIT License
