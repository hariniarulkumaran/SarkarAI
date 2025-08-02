import streamlit as st
import requests

# Set page config
st.set_page_config(page_title="Sarkar AI Chat", layout="wide")

# --- Theme Toggle ---
mode = st.sidebar.radio("Choose Theme", ["🌞 Light Mode", "🌙 Dark Mode"])
dark_mode = mode == "🌙 Dark Mode"

# Inject CSS for theme and chat colors
st.markdown("""
<style>
body {
    background-color: %s;
    color: %s;
}
.chat-message.user {
    background-color: %s;
    color: black;
    padding: 12px;
    border-radius: 10px;
    margin: 5px 0;
}
.chat-message.ai {
    background-color: %s;
    color: white;
    padding: 12px;
    border-radius: 10px;
    margin: 5px 0;
}
</style>
""" % (
    "#0e1117" if dark_mode else "#ffffff",
    "#ffffff" if dark_mode else "#000000",
    "#d1ecf1" if not dark_mode else "#37474F",
    "#343a40" if not dark_mode else "#1e1e1e"
), unsafe_allow_html=True)

# --- New Chat Button ---
with st.sidebar:
    if st.button("🆕 New Chat"):
        st.session_state.messages = []

# --- Initialize messages ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Page Title ---
st.title("💬 Chat with Sarkar AI")

# --- Display Messages ---
for msg in st.session_state.messages:
    role_class = "user" if msg["role"] == "user 🙋🏻‍♂️" else "ai 🤖"
    st.markdown(f'<div class="chat-message {role_class}">{msg["content"]}</div>', unsafe_allow_html=True)

# --- Chat Input ---
if prompt := st.chat_input("Ask me anything..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.markdown(f'<div class="chat-message user">{prompt}</div>', unsafe_allow_html=True)

    # Get AI response
    response = requests.post("http://localhost:5000/api/query", json={"question": prompt})
    answer = response.json().get("answer", "Sorry, I couldn't find an answer.") if response.status_code == 200 else "Error: Could not reach backend."

    # Show AI response
    st.markdown(f'<div class="chat-message ai">{answer}</div>', unsafe_allow_html=True)
    st.session_state.messages.append({"role": "ai", "content": answer})
