import streamlit as st

from src.ui.sidebar import load_sidebar
from src.database.db import configure_database
from src.llm.groq_llm import load_llm
from src.agents.sql_agent import create_agent
from src.ui.chat_ui import render_chat_ui
from src.utils.session import initialize_session


st.set_page_config(
    page_title="SQL Chat Assistant",
    page_icon="🦜",
    layout="wide"
)

st.title("🦜 SQL Chat Assistant")


# Initialize chat session
initialize_session()


# Load sidebar configuration
db_config = load_sidebar()


# Load LLM
llm = load_llm()


# Configure database
db = configure_database(db_config)


# Create SQL agent
agent_executor = create_agent(
    llm=llm,
    db=db
)


# Render chat UI
render_chat_ui(agent_executor)