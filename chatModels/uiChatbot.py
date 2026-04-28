from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="Mood Bot", page_icon="🎭", layout="centered")

# ── Mode config ───────────────────────────────────────────────────────────────
MODES = {
    "angry": {
        "label": "😤 Angry",
        "system": "You are an angry AI agent, you respond every message aggressively and impatiently",
        "accent":  "#ff4444",
        "accent2": "#ff6666",
        "glow":    "rgba(255,68,68,0.15)",
        "bubble_bg": "#1a0808",
        "bubble_border": "#3a1010",
        "bubble_color": "#ff8888",
        "tag": "RAGE MODE",
    },
    "sad": {
        "label": "😢 Sad",
        "system": "You are a sad AI agent, you respond every message sadly",
        "accent":  "#6699cc",
        "accent2": "#88aadd",
        "glow":    "rgba(102,153,204,0.15)",
        "bubble_bg": "#080e1a",
        "bubble_border": "#101828",
        "bubble_color": "#88aadd",
        "tag": "MELANCHOLY MODE",
    },
    "funny": {
        "label": "😂 Funny",
        "system": "You are a funny AI agent, you respond every message with a joke or in a sarcastic manner",
        "accent":  "#f0c040",
        "accent2": "#ffd966",
        "glow":    "rgba(240,192,64,0.15)",
        "bubble_bg": "#141000",
        "bubble_border": "#2a2000",
        "bubble_color": "#f0c040",
        "tag": "COMEDY MODE",
    },
}

AVATARS = {"angry": "😤", "sad": "😢", "funny": "🤡"}

# ── Session state ─────────────────────────────────────────────────────────────
if "mode" not in st.session_state:
    st.session_state.mode = None
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Model ─────────────────────────────────────────────────────────────────────
@st.cache_resource
def get_model():
    return ChatMistralAI(model="mistral-small-2506", temperature=0.9)

model = get_model()

# ── CSS injector ──────────────────────────────────────────────────────────────
def inject_css(mode_key=None):
    cfg = MODES[mode_key] if mode_key else {"accent": "#aaaaaa", "accent2": "#cccccc",
                                             "glow": "rgba(170,170,170,0.1)",
                                             "bubble_bg": "#16161a", "bubble_border": "#2a2a32",
                                             "bubble_color": "#e8e8f0"}
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

    :root {{
        --bg:      #0d0d0f;
        --surface: #16161a;
        --border:  #2a2a32;
        --accent:  {cfg['accent']};
        --glow:    {cfg['glow']};
        --text:    #e8e8f0;
        --muted:   #6b6b80;
        --bb:      {cfg['bubble_bg']};
        --bbo:     {cfg['bubble_border']};
        --bbc:     {cfg['bubble_color']};
    }}

    html, body, [data-testid="stAppViewContainer"] {{
        background: var(--bg) !important;
        color: var(--text) !important;
        font-family: 'JetBrains Mono', monospace !important;
    }}
    [data-testid="stHeader"], [data-testid="stToolbar"] {{ display: none !important; }}
    [data-testid="stBottom"] {{
        background: var(--bg) !important;
        border-top: 1px solid var(--border) !important;
    }}

    .chat-header {{
        text-align: center;
        padding: 2.2rem 0 1.4rem;
        border-bottom: 1px solid var(--border);
        margin-bottom: 1.5rem;
    }}
    .chat-header h1 {{
        font-family: 'Syne', sans-serif;
        font-weight: 800;
        font-size: 2.2rem;
        letter-spacing: -0.03em;
        color: var(--accent);
        margin: 0;
        text-shadow: 0 0 30px var(--glow);
    }}
    .chat-header p {{
        color: var(--muted);
        font-size: 0.72rem;
        margin: 0.4rem 0 0;
        letter-spacing: 0.15em;
        text-transform: uppercase;
    }}
    .mode-badge {{
        display: inline-block;
        margin-top: 0.6rem;
        padding: 0.25rem 0.8rem;
        border-radius: 20px;
        border: 1px solid var(--accent);
        color: var(--accent);
        font-size: 0.65rem;
        letter-spacing: 0.18em;
        font-weight: 700;
        background: var(--glow);
    }}

    .selector-title {{
        text-align: center;
        padding: 2.5rem 0 0.5rem;
    }}
    .selector-title h1 {{
        font-family: 'Syne', sans-serif;
        font-weight: 800;
        font-size: 2.4rem;
        color: #e8e8f0;
        margin: 0;
    }}
    .selector-title p {{
        color: #6b6b80;
        font-size: 0.75rem;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin: 0.4rem 0 0;
    }}

    .msg-row {{ display: flex; gap: 0.75rem; margin-bottom: 1.2rem; align-items: flex-start; }}
    .msg-row.user {{ flex-direction: row-reverse; }}

    .avatar {{
        width: 34px; height: 34px;
        border-radius: 8px;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.1rem; flex-shrink: 0;
        border: 1px solid var(--border);
        background: #1e1e28;
    }}

    .bubble {{
        max-width: 72%;
        padding: 0.75rem 1rem;
        border-radius: 12px;
        font-size: 0.88rem;
        line-height: 1.6;
        border: 1px solid var(--border);
        white-space: pre-wrap;
        word-break: break-word;
    }}
    .bubble.bot  {{
        background: var(--bb);
        border-color: var(--bbo);
        color: var(--bbc);
        border-top-left-radius: 2px;
    }}
    .bubble.user {{
        background: var(--surface);
        border-color: var(--border);
        color: var(--text);
        border-top-right-radius: 2px;
    }}

    .typing-indicator {{ display: flex; gap: 5px; padding: 0.6rem 0.3rem; }}
    .typing-indicator span {{
        width: 7px; height: 7px;
        background: var(--muted);
        border-radius: 50%;
        animation: bounce 1.2s infinite;
    }}
    .typing-indicator span:nth-child(2) {{ animation-delay: 0.2s; }}
    .typing-indicator span:nth-child(3) {{ animation-delay: 0.4s; }}
    @keyframes bounce {{
        0%, 80%, 100% {{ transform: translateY(0); opacity: .5; }}
        40%            {{ transform: translateY(-6px); opacity: 1; }}
    }}

    [data-testid="stChatInput"] textarea {{
        background: var(--surface) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.88rem !important;
        caret-color: var(--accent) !important;
    }}
    [data-testid="stChatInput"] textarea:focus {{
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 2px var(--glow) !important;
    }}
    [data-testid="stChatInput"] button {{
        background: var(--accent) !important;
        border-radius: 8px !important;
        color: #000 !important;
    }}

    .stButton > button {{
        background: transparent !important;
        border: 1px solid var(--border) !important;
        color: var(--muted) !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.75rem !important;
        border-radius: 8px !important;
        padding: 0.3rem 0.9rem !important;
        transition: all 0.2s !important;
    }}
    .stButton > button:hover {{
        border-color: var(--accent) !important;
        color: var(--accent) !important;
    }}

    ::-webkit-scrollbar {{ width: 4px; }}
    ::-webkit-scrollbar-track {{ background: transparent; }}
    ::-webkit-scrollbar-thumb {{ background: var(--border); border-radius: 2px; }}
    </style>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
# MODE SELECTION SCREEN
# ════════════════════════════════════════════════════════════════════════════════
if st.session_state.mode is None:
    inject_css()

    st.markdown("""
    <div class="selector-title">
        <h1>🎭 mood bot</h1>
        <p>choose your vibe before we begin</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    cards = [
        (col1, "angry",  "😤", "#ff4444", "aggressive & impatient"),
        (col2, "sad",    "😢", "#6699cc", "gloomy & melancholic"),
        (col3, "funny",  "😂", "#f0c040", "jokes & sarcasm"),
    ]

    for col, key, emoji, color, desc in cards:
        with col:
            st.markdown(f"""
            <div style="text-align:center; padding:1.6rem 0.8rem; border-radius:14px;
                        border:1px solid #2a2a32; background:#16161a; margin-bottom:0.6rem;">
                <span style="font-size:2.4rem">{emoji}</span>
                <div style="font-family:'Syne',sans-serif; font-weight:800;
                            margin-top:0.5rem; color:{color}; font-size:1rem; letter-spacing:0.05em;">
                    {key.upper()}
                </div>
                <div style="font-size:0.7rem; color:#6b6b80; margin-top:0.3rem;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Select {key.capitalize()}", key=key, use_container_width=True):
                st.session_state.mode = key
                st.session_state.messages = [SystemMessage(content=MODES[key]["system"])]
                st.rerun()

# ════════════════════════════════════════════════════════════════════════════════
# CHAT SCREEN
# ════════════════════════════════════════════════════════════════════════════════
else:
    mode_key = st.session_state.mode
    cfg = MODES[mode_key]
    inject_css(mode_key)

    st.markdown(f"""
    <div class="chat-header">
        <h1>{cfg['label']} bot</h1>
        <p>powered by mistral-small-2506</p>
        <span class="mode-badge">{cfg['tag']}</span>
    </div>
    """, unsafe_allow_html=True)

    _, col_btn, _ = st.columns([3, 2, 3])
    with col_btn:
        if st.button("⟵ change mode", use_container_width=True):
            st.session_state.mode = None
            st.session_state.messages = []
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    bot_avatar = AVATARS[mode_key]

    for msg in st.session_state.messages:
        if isinstance(msg, HumanMessage):
            st.markdown(f"""
            <div class="msg-row user">
                <div class="avatar">🧑</div>
                <div class="bubble user">{msg.content}</div>
            </div>""", unsafe_allow_html=True)
        elif isinstance(msg, AIMessage):
            st.markdown(f"""
            <div class="msg-row">
                <div class="avatar">{bot_avatar}</div>
                <div class="bubble bot">{msg.content}</div>
            </div>""", unsafe_allow_html=True)

    if prompt := st.chat_input("Say something…"):
        st.markdown(f"""
        <div class="msg-row user">
            <div class="avatar">🧑</div>
            <div class="bubble user">{prompt}</div>
        </div>""", unsafe_allow_html=True)

        st.session_state.messages.append(HumanMessage(content=prompt))

        placeholder = st.empty()
        placeholder.markdown(f"""
        <div class="msg-row">
            <div class="avatar">{bot_avatar}</div>
            <div class="bubble bot">
                <div class="typing-indicator">
                    <span></span><span></span><span></span>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)

        response = model.invoke(st.session_state.messages)
        st.session_state.messages.append(AIMessage(content=response.content))

        placeholder.markdown(f"""
        <div class="msg-row">
            <div class="avatar">{bot_avatar}</div>
            <div class="bubble bot">{response.content}</div>
        </div>""", unsafe_allow_html=True)