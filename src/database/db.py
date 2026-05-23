import sqlite3

from pathlib import Path
from sqlalchemy import create_engine

from langchain_community.utilities import SQLDatabase

from src.constants.constants import (
    LOCAL_DB,
    MYSQL_DB
)


def configure_database(config):

    db_uri = config["db_uri"]

    if db_uri == LOCAL_DB:

        db_path = Path(__file__).resolve().parent.parent.parent / "student.db"

        creator = lambda: sqlite3.connect(
            f"file:{db_path}?mode=ro",
            uri=True
        )

        engine = create_engine(
            "sqlite:///",
            creator=creator
        )

        db = SQLDatabase(
            engine,
            sample_rows_in_table_info=3
        )

        return db

    elif db_uri == MYSQL_DB:

        mysql_uri = (
            f"mysql+mysqlconnector://"
            f"{config['mysql_user']}:"
            f"{config['mysql_password']}"
            f"@{config['mysql_host']}/"
            f"{config['mysql_db']}"
        )

        db = SQLDatabase.from_uri(
            mysql_uri,
            sample_rows_in_table_info=3
        )

        return db