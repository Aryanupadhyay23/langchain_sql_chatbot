import streamlit as st


def initialize_session():

    if "messages" not in st.session_state:

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Ask me anything "
                    "about your database."
                )
            }
        ]