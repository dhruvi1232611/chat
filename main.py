import uuid
from graph import app
import streamlit as st
from limit_token import check_tokens
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="RAG AI model",
    page_icon="⚙️",
    layout="wide",
)
st.header("Learning Assistant 🤖")

#initialize the session
if "chats" not in st.session_state:
    st.session_state.chats  = {}
if "current_chat" not in st.session_state:
    st.session_state.current_chat = None

#create default chat
if not st.session_state.chats:
    default_id = str(uuid.uuid4())
    st.session_state.chats[default_id] = {"name": "New Chat","history":[]}
    st.session_state.current_chat = default_id
current_chat_id=st.session_state.current_chat
chat_history=st.session_state.chats[current_chat_id]["history"]

#sidebar
st.sidebar.header("Chats")
if st.sidebar.button("➕ New Chat"):
    chat_id = str(uuid.uuid4())
    st.session_state.chats[chat_id] = {"name": "New Chat","history":[]}
    st.session_state.current_chat = chat_id
    st.rerun()

for chat_id,chat in st.session_state.chats.items():
    if st.sidebar.button(chat["name"],key=chat_id):
        st.session_state.current_chat = chat_id

#return history
for msg in chat_history:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown(msg["content"])
    else:
        with st.chat_message("assistant"):
            st.markdown(msg["content"])
            for img in msg.get("image", []):
                if img and os.path.exists(img):
                    st.image(img)

user_input = st.chat_input("Ask something...")

if user_input:
    if not check_tokens(len(user_input)):
        st.error("Token limit reached")
        st.stop()

    #if no chat exists yet,create one
    if st.session_state.current_chat is None:
        chat_id = str(uuid.uuid4())
        st.session_state.chats[chat_id] = {"name": "New Chat", "history": []}
        st.session_state.current_chat = chat_id
        current_chat_id = chat_id
        chat_history = st.session_state.chats[current_chat_id]["history"]

    with st.chat_message("user"):
        st.markdown(user_input)

    state = {
        "question": user_input,
        "history": chat_history.copy(),
        "context": "",
        "image": [],
        "page": [],
    }

    response = app.invoke(state,config={"configurable": {"thread_id":current_chat_id}})
    result = response["response"]

    chat_history.append({"role":"user","content":user_input})
    chat_history.append({"role":"assistant","content":result,"image":response.get("image",[])})

    if st.session_state.chats[current_chat_id]["name"] == "New Chat":
        words = result.strip().split()
        chat_name = " ".join(words[:5]) if len(words) >= 5 else " ".join(words)
        st.session_state.chats[current_chat_id]["name"] = chat_name

    st.markdown(result)
    #for img in response.get("image", []):
        #if img and os.path.exists(img):
            #st.image(img)
        #else:
            #st.warning(f"Image not found: {img}")


