project/
│
├── app.py
├── requirements.txt
├── .env
├── student.db
│
├── src/
│   ├── __init__.py
│   │
│   ├── config/
│   │   ├── settings.py
│   │
│   ├── database/
│   │   ├── db.py
│   │
│   ├── llm/
│   │   ├── groq_llm.py
│   │
│   ├── agents/
│   │   ├── sql_agent.py
│   │
│   ├── ui/
│   │   ├── sidebar.py
│   │   ├── chat_ui.py
│   │
│   ├── utils/
│   │   ├── session.py
│   │
│   └── constants/
│       ├── constants.py
│
└── data/
    └── create_database.py