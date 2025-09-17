# chat_bot.py
import streamlit as st
import sqlite3
import google.generativeai as genai
import base64

# ------------------------
# Setup Gemini API
# ------------------------
genai.configure(api_key="")  # paste your key here
MODEL = "gemini-2.5-flash"

# ------------------------
# DB for long-term memory
# ------------------------
DB_FILE = "chat_memory.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS memory
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  role TEXT,
                  content TEXT)''')
    conn.commit()
    conn.close()

def save_message(role, content):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO memory (role, content) VALUES (?, ?)", (role, content))
    conn.commit()
    conn.close()

def load_memory():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT role, content FROM memory ORDER BY id")
    rows = c.fetchall()
    conn.close()
    return [{"role": r, "content": c} for r, c in rows]

def clear_memory():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM memory")
    conn.commit()
    conn.close()

# ------------------------
# Chat with Gemini
# ------------------------
def chat_with_gemini(prompt, history, image=None):
    messages = [{"role": h["role"], "parts": [h["content"]]} for h in history]
    messages.append({"role": "user", "parts": [prompt]})

    model = genai.GenerativeModel(MODEL)

    if image:
        img_bytes = image.read()
        response = model.generate_content(
            [*messages, {"role": "user", "parts": [prompt, {"mime_type": "image/png", "data": img_bytes}]}]
        )
    else:
        response = model.generate_content(messages)

    return response.text

# ------------------------
# Streamlit UI
# ------------------------
st.set_page_config(page_title="Super Chatbot", page_icon="🤖", layout="wide")

USER_AVATAR = "https://cdn-icons-png.flaticon.com/512/847/847969.png"
BOT_AVATAR = "https://cdn-icons-png.flaticon.com/512/4712/4712100.png"
VERIFIED_ICON = "https://cdn-icons-png.flaticon.com/512/845/845646.png"

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    uploaded_image = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if st.button("🗑️ Clear Chat History"):
        clear_memory()
        st.session_state.chat_history = []
        st.success("Chat history cleared!")

# --- Custom CSS ---
st.markdown(
    """
    <style>
    body {
        background-color: white !important;
        color: black !important;
    }
    .chat-container {
        display: flex;
        align-items: flex-end;
        margin-bottom: 12px;
        max-width: 80%;
    }
    .chat-container.user {
        justify-content: flex-end;
        margin-left: auto;
    }
    .chat-container.model {
        justify-content: flex-start;
        margin-right: auto;
    }
    .chat-bubble {
        padding: 12px 16px;
        border-radius: 12px;
        font-size: 18px;
        line-height: 1.5;
        max-width: 80%;
        word-wrap: break-word;
    }
    .chat-user {
        background-color: #d1e7dd;
        color: black;
    }
    .chat-model {
        background-color: #f8f9fa;
        color: black;
        border: 1px solid #ddd;
    }
    .chat-avatar {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        margin: 0 8px;
    }
    .verified {
        width: 16px;
        vertical-align: middle;
        margin-left: 6px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🤖 AI Super Chat Assistant")

# ✅ Initialize DB
init_db()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = load_memory()

# Display old chat history
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(
            f"""
            <div class="chat-container user">
                <div class="chat-bubble chat-user">{msg['content']}</div>
                <img src="{USER_AVATAR}" class="chat-avatar">
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div class="chat-container model">
                <img src="{BOT_AVATAR}" class="chat-avatar">
                <div class="chat-bubble chat-model">{msg['content']} 
                    <img src="{VERIFIED_ICON}" class="verified">
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

# User input
if prompt := st.chat_input("Type your message..."):
    # Show user message
    st.markdown(
        f"""
        <div class="chat-container user">
            <div class="chat-bubble chat-user">{prompt}</div>
            <img src="{USER_AVATAR}" class="chat-avatar">
        </div>
        """,
        unsafe_allow_html=True
    )
    save_message("user", prompt)
    st.session_state.chat_history.append({"role": "user", "content": prompt})

    # Gemini response
    response = chat_with_gemini(prompt, st.session_state.chat_history, uploaded_image)
    st.markdown(
        f"""
        <div class="chat-container model">
            <img src="{BOT_AVATAR}" class="chat-avatar">
            <div class="chat-bubble chat-model">{response} 
                <img src="{VERIFIED_ICON}" class="verified">
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    save_message("model", response)
    st.session_state.chat_history.append({"role": "model", "content": response})
