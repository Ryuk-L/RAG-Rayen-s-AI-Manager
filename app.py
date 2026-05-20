import streamlit as st
import requests
from datetime import datetime

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(
    page_title="Ask Rayen",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700&family=Inter:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f5f2ee;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding-top: 3rem;
    padding-bottom: 3rem;
    max-width: 680px;
}

.header-wrap {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 2.5rem;
    padding-bottom: 1.5rem;
    border-bottom: 1.5px solid #d6cfc6;
}
.avatar-box {
    width: 52px; height: 52px;
    background: #1a1a1a;
    border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.1rem;
    color: #f5f2ee;
    flex-shrink: 0;
}
.header-text-wrap { flex: 1; }
.header-name {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #1a1a1a;
    margin: 0;
    letter-spacing: -0.5px;
}
.header-role {
    font-size: 0.78rem;
    color: #8a7f74;
    font-weight: 400;
    margin: 0;
}
.status-badge {
    background: #e8f5e9;
    color: #2e7d32;
    font-size: 0.72rem;
    font-weight: 500;
    padding: 0.3rem 0.75rem;
    border-radius: 20px;
    border: 1px solid #c8e6c9;
}

.chips-label {
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #8a7f74;
    margin-bottom: 0.6rem;
}

.chat-block { margin-bottom: 1.6rem; }

.bubble-user {
    background: #1a1a1a;
    color: #f5f2ee;
    border-radius: 16px 16px 4px 16px;
    padding: 0.9rem 1.1rem;
    font-size: 0.9rem;
    line-height: 1.6;
    margin-left: 3rem;
}
.bubble-ai-wrap {
    display: flex;
    gap: 0.75rem;
    align-items: flex-start;
    margin-top: 0.6rem;
}
.ai-avatar {
    width: 32px; height: 32px;
    background: #e8e2da;
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.7rem;
    color: #1a1a1a;
    flex-shrink: 0;
    margin-top: 2px;
}
.bubble-ai {
    background: #ffffff;
    color: #2a2a2a;
    border-radius: 4px 16px 16px 16px;
    padding: 0.9rem 1.1rem;
    font-size: 0.9rem;
    line-height: 1.65;
    border: 1px solid #e8e2da;
    flex: 1;
}
.bubble-time {
    font-size: 0.67rem;
    color: #b0a89e;
    margin-top: 0.35rem;
    text-align: right;
}
.bubble-time-left {
    font-size: 0.67rem;
    color: #b0a89e;
    margin-top: 0.35rem;
    padding-left: 40px;
}

.section-divider {
    border: none;
    border-top: 1px solid #d6cfc6;
    margin: 1.8rem 0;
}

.stTextInput > div > div > input {
    background: #ffffff !important;
    border: 1.5px solid #d6cfc6 !important;
    border-radius: 12px !important;
    color: #1a1a1a !important;
    padding: 0.8rem 1rem !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
    box-shadow: none !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: #1a1a1a !important;
    box-shadow: none !important;
}
.stTextInput > div > div > input::placeholder {
    color: #b0a89e !important;
}

.stButton > button {
    background: #1a1a1a !important;
    color: #f5f2ee !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.65rem 1.5rem !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    width: 100% !important;
    transition: background 0.18s, transform 0.12s !important;
}
.stButton > button:hover {
    background: #333333 !important;
    transform: translateY(-1px) !important;
}

.stSpinner > div { border-top-color: #1a1a1a !important; }

.empty-state {
    text-align: center;
    padding: 2.5rem 1rem;
    color: #b0a89e;
    font-size: 0.88rem;
    line-height: 1.7;
}
.empty-icon { font-size: 2rem; display: block; margin-bottom: 0.75rem; }
</style>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "pending_question" not in st.session_state:
    st.session_state.pending_question = ""

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-wrap">
    <div class="avatar-box">R</div>
    <div class="header-text-wrap">
        <p class="header-name">Rayen</p>
        <p class="header-role">Manager · Knowledge Base</p>
    </div>
    <span class="status-badge">● Online</span>
</div>
""", unsafe_allow_html=True)



# ── Chat history ───────────────────────────────────────────────────────────────
if not st.session_state.history:
    st.markdown("""
    <div class="empty-state">
        <span class="empty-icon">💬</span>
        Ask Rayen anything about the project.<br>
        Use the quick questions above or type your own.
    </div>
    """, unsafe_allow_html=True)
else:
    for entry in st.session_state.history:
        ts = entry.get("time", "")
        st.markdown(f"""
        <div class="chat-block">
            <div class="bubble-user">{entry['question']}</div>
            <div class="bubble-time">{ts}</div>
            <div class="bubble-ai-wrap">
                <div class="ai-avatar">R</div>
                <div class="bubble-ai">{entry['answer']}</div>
            </div>
            <div class="bubble-time-left">{ts}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ── Input ──────────────────────────────────────────────────────────────────────
default_val = st.session_state.pending_question
if st.session_state.pending_question:
    st.session_state.pending_question = ""

question = st.text_input(
    "",
    value=default_val,
    placeholder="Ask Rayen a question…",
    label_visibility="collapsed",
    key="question_input"
)

col_ask, col_clear = st.columns([3, 1])
with col_ask:
    ask_clicked = st.button("Send →", key="ask_btn")
with col_clear:
    if st.session_state.history:
        if st.button("Clear", key="clear_btn"):
            st.session_state.history = []
            st.rerun()

# ── API call ───────────────────────────────────────────────────────────────────
if ask_clicked:
    if not question.strip():
        st.warning("Please enter a question first.")
    else:
        with st.spinner("Rayen is thinking…"):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=30
                )
                if response.status_code == 200:
                    data = response.json()
                    answer = data.get("answer", "No answer returned.")
                    st.session_state.history.append({
                        "question": question,
                        "answer": answer,
                        "time": datetime.now().strftime("%H:%M"),
                    })
                    st.rerun()
                else:
                    st.error(f"API returned status {response.status_code}. Is the backend running?")
            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to the API. Make sure your backend is running on port 8000.")
            except requests.exceptions.Timeout:
                st.error("Request timed out. The backend took too long to respond.")
            except Exception as e:
                st.error(f"Unexpected error: {e}")