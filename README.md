---
title: SQL Chat Assistant
emoji: 🦜
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.57.0
app_file: app.py
pinned: false
license: mit
---

# 🦜 SQL Chat Assistant

An AI-powered SQL chatbot built using LangChain, Groq, Streamlit, and SQLite/MySQL that converts natural language into SQL queries and provides intelligent database insights.

---

# Features

- Chat with SQLite databases
- Connect your own MySQL database
- Natural language to SQL conversion
- Powered by Groq LLMs
- Built with LangChain SQL Agent
- Streamlit chat interface
- Supports Hugging Face deployment
- Environment variable support using `.env` and Hugging Face Secrets

---

# Tech Stack

- Streamlit
- LangChain
- LangChain Community
- Groq
- SQLite
- MySQL
- SQLAlchemy

---

# Project Structure

```bash
.
├── app.py
├── requirements.txt
├── Dockerfile
├── student.db
├── data/
│   └── create_database.py
│
├── src/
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

# Local Setup

## Clone Repository

```bash
git clone https://github.com/your-username/langchain-sql-chatbot.git

cd langchain-sql-chatbot
```

---

## Create Virtual Environment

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

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Create `.env`

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Run Application

```bash
streamlit run app.py
```

---

# Hugging Face Deployment

## Create Hugging Face Space

- Choose:
  - SDK → Streamlit
  - Visibility → Public or Private

---

## Add Secret

Go to:

```text
Settings → Secrets
```

Add:

```text
Key: GROQ_API_KEY
Value: your_actual_groq_key
```

---

## Upload Files

Upload:
- app.py
- requirements.txt
- Dockerfile
- student.db
- src/
- data/

---

# Supported Databases

- SQLite
- MySQL

---

# Example Questions

```text
Show top 5 students by marks

How many students are in Data Science?

List students from Delhi

Average marks by class

Show students with attendance greater than 90%
```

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

# License

MIT License