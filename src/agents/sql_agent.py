from langchain_community.agent_toolkits.sql.toolkit import (
    SQLDatabaseToolkit
)

from langchain_community.agent_toolkits.sql.base import (
    create_sql_agent
)


def create_agent(llm, db):

    toolkit = SQLDatabaseToolkit(
        db=db,
        llm=llm
    )

    agent_executor = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        verbose=True,
        handle_parsing_errors=True
    )

    return agent_executor