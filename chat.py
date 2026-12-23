import os

import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"

st.set_page_config(page_title="AI Chatbot", page_icon="💬")
st.title("AI Chatbot")

if not os.getenv("GEMINI_API_KEY"):
    st.error(
        "GEMINI_API_KEY is not set. Set it in your terminal, "
        "then run this app again from the same terminal."
    )
    st.stop()


@st.cache_resource
def get_client():
    return genai.Client()


def reset_chat():
    st.session_state.messages = []
    st.session_state.last_id = None


def stream_reply(question):
    """Yield the reply piece by piece and remember the conversation."""
    stream = get_client().interactions.create(
        model=MODEL,
        input=question,
        previous_interaction_id=st.session_state.last_id,
        stream=True,
    )
    for event in stream:
        if event.event_type == "step.delta" and event.delta.type == "text":
            yield event.delta.text
        elif event.event_type == "interaction.completed":
            st.session_state.last_id = event.interaction.id
        elif event.event_type == "error":
            raise RuntimeError(event.error.message)


if "messages" not in st.session_state:
    reset_chat()

with st.sidebar:
    st.button("New chat", on_click=reset_chat, use_container_width=True)
    st.caption(f"Model: {MODEL}")

# Show the conversation so far
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Type your message")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            answer = st.write_stream(stream_reply(question))
            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )
        except Exception as error:
            st.error(f"Could not get a reply: {error}")