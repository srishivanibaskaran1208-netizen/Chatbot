import os

import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"

st.set_page_config(page_title="AI Chatbot", page_icon="💬")
st.title("AI Chatbot")

if not os.getenv("GEMINI_API_KEY"):
    st.error("GEMINI_API_KEY is not set. Add it to your app's secrets or terminal.")
    st.stop()


@st.cache_resource
def get_client():
    return genai.Client()


def new_chat():
    # Reuse the latest chat if it is still empty
    if not st.session_state.chats or st.session_state.chats[-1]["messages"]:
        st.session_state.chats.append({"messages": [], "last_id": None})
    st.session_state.current = len(st.session_state.chats) - 1


def open_chat(index):
    st.session_state.current = index


def stream_reply(chat, question):
    """Yield the reply piece by piece and remember the conversation."""
    stream = get_client().interactions.create(
        model=MODEL,
        input=question,
        previous_interaction_id=chat["last_id"],
        stream=True,
    )
    for event in stream:
        if event.event_type == "step.delta" and event.delta.type == "text":
            yield event.delta.text
        elif event.event_type == "interaction.completed":
            chat["last_id"] = event.interaction.id
        elif event.event_type == "error":
            raise RuntimeError(event.error.message)


if "chats" not in st.session_state:
    st.session_state.chats = []
    new_chat()

chat = st.session_state.chats[st.session_state.current]

# Show the selected conversation
for message in chat["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Type your message")

if question:
    chat["messages"].append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            answer = st.write_stream(stream_reply(chat, question))
            chat["messages"].append({"role": "assistant", "content": answer})
        except Exception as error:
            st.error(f"Could not get a reply: {error}")

# The sidebar is drawn last so a new chat's title appears right away
with st.sidebar:
    st.button("New chat", on_click=new_chat, use_container_width=True)
    st.subheader("History")
    for index, item in reversed(list(enumerate(st.session_state.chats))):
        if item["messages"]:
            st.button(
                item["messages"][0]["content"][:30],
                key=f"chat_{index}",
                on_click=open_chat,
                args=(index,),
                use_container_width=True,
            )
    st.caption(f"Model: {MODEL}")