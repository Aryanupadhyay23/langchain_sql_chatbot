import streamlit as st

from langchain_community.callbacks.streamlit import (
    StreamlitCallbackHandler
)


def render_chat_ui(agent_executor):

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.write(message["content"])

    user_query = st.chat_input(
        "Ask anything from the database"
    )

    if user_query:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_query
            }
        )

        with st.chat_message("user"):

            st.write(user_query)

        with st.chat_message("assistant"):

            streamlit_callback = (
                StreamlitCallbackHandler(
                    st.container()
                )
            )

            try:

                response = agent_executor.invoke(
                    {
                        "input": user_query
                    },
                    {
                        "callbacks": [
                            streamlit_callback
                        ]
                    }
                )

                output = response["output"]

                st.write(output)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": output
                    }
                )

            except Exception as e:

                error_message = (
                    f"Error: {str(e)}"
                )

                st.error(error_message)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message
                    }
                )