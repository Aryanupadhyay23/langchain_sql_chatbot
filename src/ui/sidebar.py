import streamlit as st

from src.constants.constants import (
    LOCAL_DB,
    MYSQL_DB
)


def load_sidebar():

    radio_options = [
        "Use SQLite Database",
        "Connect MySQL Database"
    ]

    selected_option = st.sidebar.radio(
        "Choose Database",
        radio_options
    )

    if selected_option == radio_options[1]:

        return {
            "db_uri": MYSQL_DB,
            "mysql_host": st.sidebar.text_input(
                "MySQL Host"
            ),
            "mysql_user": st.sidebar.text_input(
                "MySQL User"
            ),
            "mysql_password": st.sidebar.text_input(
                "MySQL Password",
                type="password"
            ),
            "mysql_db": st.sidebar.text_input(
                "Database Name"
            )
        }

    return {
        "db_uri": LOCAL_DB
    }