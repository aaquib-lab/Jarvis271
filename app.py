import streamlit as st
import datetime
import random
import pyjokes
import requests
import webbrowser
import time
import base64

# ============================================
# PAGE SETUP
# ============================================

st.set_page_config(
    page_title="⚡ JARVIS - Iron Man AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# HIDE STREAMLIT DEFAULT UI
# ============================================

hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            .stAppDeployButton {display:none;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# ============================================
# PERFECT IRON MAN CSS
# ============================================

st.markdown("""
<style>
    /* ===== BACKGROUND ===== */
    .stApp {
        background: radial-gradient(ellipse at center, #0a0a1a 0%, #1a0a2e 40%, #0a0a1a 100%);
        min-height: 100vh;
    }
    
    /* ===== GLOW ANIMATION ===== */
    @keyframes glow {
        0% { text-shadow: 0 0 20px #00ff88, 0 0 40px #00ff8844; }
        50% { text-shadow: 0 0 40px #00ff88, 0 0 80px #00ff8866, 0 0 120px #00ff8833; }
        100% { text-shadow: 0 0 20px #00ff88, 0 0 40px #00ff8844; }
    }
    
    @keyframes pulse {
        0% { opacity: 1; border-color: #00ff8844; }
        50% { opacity: 0.7; border-color: #00ff88aa; }
        100% { opacity: 1; border-color: #00ff8844; }
    }
    
    @keyframes blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.2; }
    }
    
    @keyframes scanline {
        0% { background-position: 0 0; }
        100% { background-position: 0 100%; }
    }
    
    /* ===== MAIN CONTAINER ===== */
    .main-container {
        max-width: 800px;
        margin: 0 auto;
        padding: 20px;
    }
    
    /* ===== MENU BAR ===== */
    .menu-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 12px 20px;
        background: rgba(0,255,136,0.03);
        border-bottom: 1px solid #00ff8822;
        border-radius: 12px 12px 0 0;
        margin-bottom: 10px;
    }
    
    .menu-left {
        color: #00ff88;
        font-size: 14px;
        font-weight: bold;
        letter-spacing: 4px;
        font-family: 'Courier New', monospace;
    }
    
    .menu-right {
        color: #8888aa;
        font-size: 12px;
        padding: 6px 18px;
        border: 1px solid #00ff8833;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s;
        font-family: 'Courier New', monospace;
    }
    
    .menu-right:hover {
        color: #00ff88;
        border-color: #00ff88;
        background: rgba(0,255,136,0.05);
    }
    
    /* ===== TITLE ===== */
    .title-container {
        text-align: center;
        padding: 15px 0 5px 0;
    }
    
    .main-title {
        font-size: 72px;
        font-weight: bold;
        color: #00ff88;
        animation: glow 2s ease-in-out infinite alternate;
        font-family: 'Courier New', monospace;
        letter-spacing: 14px;
        margin: 0;
        line-height: 1;
    }
    
    .sub-title {
        color: #666688;
        font-size: 14px;
        font-family: 'Courier New', monospace;
        letter-spacing: 10px;
        margin-top: -5px;
    }
    
    /* ===== NEURAL SYNC ===== */
    .neural-container {
        text-align: center;
        padding: 12px 0;
        margin: 8px 0;
    }
    
    .neural-box {
        display: inline-block;
        padding: 10px 35px;
        border: 1px solid #00ff8844;
        border-radius: 10px;
        background: rgba(0,255,136,0.02);
        animation: pulse 2s ease-in-out infinite;
    }
    
    .neural-text {
        color: #00ff88;
        font-size: 16px;
        font-family: 'Courier New', monospace;
        letter-spacing: 4px;
    }
    
    .neural-percent {
        color: #00ff88;
        font-size: 18px;
        font-weight: bold;
        animation: blink 1s step-end infinite;
        font-family: 'Courier New', monospace;
    }
    
    /* ===== STATUS ===== */
    .status-container {
        text-align: center;
        padding: 8px 0;
    }
    
    .status-ready {
        color: #00ff88;
        font-size: 30px;
        font-weight: bold;
        text-shadow: 0 0 30px #00ff88;
        font-family: 'Courier New', monospace;
        letter-spacing: 8px;
    }
    
    .status-sub {
        color: #8888aa;
        font-size: 13px;
        font-family: 'Courier New', monospace;
        letter-spacing: 4px;
    }
    
    /* ===== TAP CORE ===== */
    .tap-container {
        text-align: center;
        margin: 15px 0;
    }
    
    .tap-box {
        display: inline-block;
        padding: 18px 40px;
        border: 2px dashed #00ff8866;
        border-radius: 18px;
        background: rgba(0,255,136,0.02);
        transition: all 0.5s;
        cursor: pointer;
    }
    
    .tap-box:hover {
        border-color: #00ff88;
        box-shadow: 0 0 60px #00ff8822;
        transform: scale(1.02);
    }
    
    .tap-icon {
        font-size: 38px;
        display: block;
        margin-bottom: 5px;
    }
    
    .tap-text {
        color: #00ff88;
        font-size: 17px;
        font-weight: bold;
        font-family: 'Courier New', monospace;
        letter-spacing: 3px;
    }
    
    .tap-sub {
        color: #666688;
        font-size: 11px;
        font-family: 'Courier New', monospace;
    }
    
    /* ===== TOUCH READY ===== */
    .touch-ready {
        text-align: center;
        color: #00ff8866;
        font-size: 11px;
        font-family: 'Courier New', monospace;
        letter-spacing: 6px;
        margin: 3px 0 10px 0;
    }
    
    /* ===== DIVIDER ===== */
    .divider {
        border: none;
        height: 1px;
        background: linear-gradient(to right, transparent, #00ff8844, transparent);
        margin: 18px 0;
    }
    
    .divider-thick {
        border: none;
        height: 2px;
        background: linear-gradient(to right, transparent, #00ff8833, transparent);
        margin: 20px 0;
    }
    
    /* ===== SECTION TITLE ===== */
    .section-title {
        color: #00ff88;
        font-size: 15px;
        font-weight: bold;
        font-family: 'Courier New', monospace;
        letter-spacing: 5px;
        margin-bottom: 12px;
    }
    
    /* ===== CARDS ===== */
    .card {
        background: rgba(255,255,255,0.02);
        border-radius: 14px;
        padding: 18px 12px;
        text-align: center;
        border: 1px solid #00ff8833;
        transition: all 0.4s;
        margin: 4px;
        cursor: pointer;
    }
    
    .card:hover {
        border-color: #00ff88;
        box-shadow: 0 0 40px #00ff8822;
        transform: translateY(-4px);
        background: rgba(0,255,136,0.03);
    }
    
    .card-icon {
        font-size: 34px;
        display: block;
        margin-bottom: 6px;
    }
    
    .card-title {
        color: #ffffff;
        font-size: 13px;
        font-weight: bold;
        font-family: 'Courier New', monospace;
    }
    
    .card-sub {
        color: #666688;
        font-size: 10px;
        font-family: 'Courier New', monospace;
    }
    
    /* ===== BUTTONS ===== */
    .stButton > button {
        background: linear-gradient(135deg, #00ff88, #00cc66);
        color: #000000;
        font-size: 13px;
        font-weight: bold;
        font-family: 'Courier New', monospace;
        border-radius: 10px;
        padding: 10px 18px;
        border: none;
        box-shadow: 0 0 25px #00ff8844;
        transition: all 0.3s;
        width: 100%;
        letter-spacing: 2px;
    }
    
    .stButton > button:hover {
        transform: scale(1.03);
        box-shadow: 0 0 50px #00ff8866;
    }
    
    /* ===== FEATURE CARDS ===== */
    .feature-card {
        background: rgba(255,255,255,0.02);
        border-radius: 10px;
        padding: 12px 16px;
        border-left: 3px solid #00ff88;
        margin: 6px 0;
        transition: all 0.3s;
    }
    
    .feature-card:hover {
        background: rgba(0,255,136,0.03);
        border-left-width: 5px;
    }
    
    .feature-title {
        color: #ffffff;
        font-size: 13px;
        font-weight: bold;
        font-family: 'Courier New', monospace;
    }
    
    .feature-desc {
        color: #8888aa;
        font-size: 11px;
        font-family: 'Courier New', monospace;
    }
    
    /* ===== YOUTUBE CARDS ===== */
    .yt-card {
        background: rgba(255,255,255,0.02);
        border-radius: 10px;
        padding: 12px;
        border: 1px solid #ff000033;
        text-align: center;
        transition: all 0.3s;
    }
    
    .yt-card:hover {
        border-color: #ff000066;
        background: rgba(255,0,0,0.02);
    }
    
    .yt-icon {
        font-size: 28px;
        display: block;
    }
    
    .yt-title {
        color: #ffffff;
        font-size: 12px;
        font-weight: bold;
        font-family: 'Courier New', monospace;
    }
    
    .yt-channel {
        color: #8888aa;
        font-size: 10px;
        font-family: 'Courier New', monospace;
    }
    
    /* ===== BOTTOM TABS ===== */
    .tabs {
        display: flex;
        justify-content: space-around;
        background: rgba(0,0,0,0.4);
        padding: 12px 8px;
        border-radius: 14px;
        border: 1px solid #00ff8822;
        margin-top: 20px;
    }
    
    .tab {
        color: #555577;
        font-size: 10px;
        font-weight: bold;
        text-align: center;
        padding: 4px 8px;
        border-radius: 8px;
        transition: all 0.3s;
        cursor: pointer;
        font-family: 'Courier New', monospace;
        letter-spacing: 1px;
    }
    
    .tab.active {
        color: #00ff88;
        text-shadow: 0 0 20px #00ff8855;
    }
    
    .tab:hover {
        color: #00ff88;
    }
    
    .tab-icon {
        display: block;
        font-size: 18px;
        margin-bottom: 2px;
    }
    
    /* ===== STATUS BAR ===== */
    .status-bar {
        display: flex;
        justify-content: space-between;
        color: #333355;
        font-size: 10px;
        font-family: 'Courier New', monospace;
        padding: 12px 5px 5px 5px;
        margin-top: 15px;
        border-top: 1px solid #00ff8811;
    }
    
    /* ===== FOOTER ===== */
    .footer {
        text-align: center;
        color: #222244;
        font-size: 10px;
        font-family: 'Courier New', monospace;
        padding: 10px 0 5px 0;
        letter-spacing: 3px;
    }
    
    /* ===== RESPONSIVE ===== */
    @media (max-width: 768px) {
        .main-title { font-size: 40px; letter-spacing: 8px; }
        .status-ready { font-size: 22px; letter-spacing: 4px; }
        .tap-box { padding: 12px 20px; }
        .tap-text { font-size: 14px; }
        .tab { font-size: 8px; padding: 2px 4px; }
        .tab-icon { font-size: 14px; }
        .menu-left { font-size: 11px; }
        .menu-right { font-size: 10px; padding: 4px 12px; }
        .card { padding: 12px 8px; }
        .card-icon { font-size: 26px; }
        .card-title { font-size: 11px; }
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# SOUND FUNCTION (Beautiful Voice)
# ============================================

def speak(text):
    """Beautiful voice output using JavaScript"""
    voice_js = f"""
    <script>
    function speakText() {{
        var msg = new SpeechSynthesisUtterance();
        msg.text = "{text}";
        msg.rate = 0.9;
        msg.pitch = 1.1;
        msg.volume = 1;
        msg.lang = 'en-US';
        window.speechSynthesis.speak(msg);
    }}
    speakText();
    </script>
    """
    st.markdown(voice_js, unsafe_allow_html=True)

# ============================================
# CONTENT
# ============================================

# ===== MENU BAR =====
st.markdown("""
<div class="menu-bar">
    <div class="menu-left">⚡ JARVIS AI</div>
    <div class="menu-right">☰ MENU</div>
</div>
""", unsafe_allow_html=True)

# ===== TITLE =====
st.markdown("""
<div class="title-container">
    <div class="main-title">⚡ JARVIS</div>
    <div class="sub-title">NEURAL CORE</div>
</div>
""", unsafe_allow_html=True)

# ===== NEURAL SYNC =====
st.markdown("""
<div class="neural-container">
    <div class="neural-box">
        <span class="neural-text">🧠 NEURAL SYNC:</span>
        <span class="neural-percent">100%</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ===== STATUS =====
st.markdown("""
<div class="status-container">
    <div class="status-ready">✅ JARVIS READY</div>
    <div class="status-sub">AI Core Online &amp; Standing By</div>
</div>
""", unsafe_allow_html=True)

# ===== TAP CORE =====
st.markdown("""
<div class="tap-container">
    <div class="tap-box">
        <span class="tap-icon">🎤</span>
        <div class="tap-text">TAP CORE TO ACTIVATE VOICE</div>
        <div class="tap-sub">Click the button below to start</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ===== VOICE ACTIVATE BUTTON =====
if st.button("🎤 ACTIVATE VOICE", key="voice_main", use_container_width=True):
    speak("Hello sir! I am Jarvis. How can I help you today?")
    st.success("🎤 Listening... Speak now!")
    st.info("💡 Try: Hello, Time, Joke, Fact, Motivation, Date")

# ===== TOUCH READY =====
st.markdown("""
<div class="touch-ready">⚡ TOUCH READY</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ============================================
# QUICK ACTIONS
# ============================================

st.markdown("""
<div class="section-title">⚡ QUICK ACTIONS &amp; TOOLS</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card">
        <span class="card-icon">🎤</span>
        <div class="card-title">Ask Voice</div>
        <div class="card-sub">TAP TO ACTIVATE</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🎤 Ask Voice", key="voice_q", use_container_width=True):
        speak("Voice activated sir!")
        st.success("🎤 Voice activated!")

with col2:
    st.markdown("""
    <div class="card">
        <span class="card-icon">📺</span>
        <div class="card-title">YouTube Hub</div>
        <div class="card-sub">WATCH ANYTHING</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("📺 YouTube Hub", key="yt_q", use_container_width=True):
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube sir!")
        st.success("📺 Opening YouTube...")

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div class="card">
        <span class="card-icon">🎵</span>
        <div class="card-title">Music Player</div>
        <div class="card-sub">PLAY YOUR SONGS</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🎵 Music Player", key="music_q", use_container_width=True):
        webbrowser.open("https://music.youtube.com")
        speak("Opening music player sir!")
        st.success("🎵 Opening Music...")

with col4:
    st.markdown("""
    <div class="card">
        <span class="card-icon">🔍</span>
        <div class="card-title">Web Search</div>
        <div class="card-sub">SEARCH ANYTHING</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔍 Web Search", key="search_q", use_container_width=True):
        webbrowser.open("https://www.google.com")
        speak("Opening Google sir!")
        st.success("🔍 Opening Google...")

st.markdown('<hr class="divider-thick">', unsafe_allow_html=True)

# ============================================
# YOUTUBE FEED
# ============================================

st.markdown("""
<div class="section-title">📺 YOUTUBE FEED</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="yt-card">
        <span class="yt-icon">🎬</span>
        <div class="yt-title">Kesariya - Brah...</div>
        <div class="yt-channel">Sony Music India</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="yt-card">
        <span class="yt-icon">🎬</span>
        <div class="yt-title">Shape of You</div>
        <div class="yt-channel">Ed Sheeran</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="yt-card">
        <span class="yt-icon">🎬</span>
        <div class="yt-title">Believer</div>
        <div class="yt-channel">Imagine Dragons</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider-thick">', unsafe_allow_html=True)

# ============================================
# FEATURES
# ============================================

st.markdown("""
<div class="section-title">🛠️ FEATURES</div>
""", unsafe_allow_html=True)

# ===== A - Age =====
st.markdown("""
<div class="feature-card">
    <div class="feature-title">🔤 A - Age Calculator</div>
    <div class="feature-desc">Calculate your age from birth year</div>
</div>
""", unsafe_allow_html=True)
birth_year = st.number_input("Enter birth year:", min_value=1900, max_value=2024, value=2010, step=1, key="age")
if st.button("Calculate Age", key="age_btn"):
    age = datetime.datetime.now().year - birth_year
    st.success(f"🎂 You are {age} years old!")

# ===== D - Date & Time =====
st.markdown("""
<div class="feature-card">
    <div class="feature-title">📅 D - Date & Time</div>
    <div class="feature-desc">Get current date, time, and day</div>
</div>
""", unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("🕐 Time", key="time"):
        st.success(f"🕐 {datetime.datetime.now().strftime('%I:%M %p')}")
with c2:
    if st.button("📅 Date", key="date"):
        st.success(f"📅 {datetime.datetime.now().strftime('%B %d, %Y')}")
with c3:
    if st.button("📆 Day", key="day"):
        st.success(f"📆 {datetime.datetime.now().strftime('%A')}")

# ===== F - Facts =====
st.markdown("""
<div class="feature-card">
    <div class="feature-title">💡 F - Facts</div>
    <div class="feature-desc">Learn amazing random facts</div>
</div>
""", unsafe_allow_html=True)
facts = [
    "The Eiffel Tower grows taller in summer",
    "A day on Venus is longer than a year",
    "Octopuses have three hearts",
    "Honey never spoils",
    "Bananas are berries"
]
if st.button("Tell me a fact", key="fact"):
    st.success(f"💡 {random.choice(facts)}")

# ===== J - Jokes =====
st.markdown("""
<div class="feature-card">
    <div class="feature-title">😂 J - Jokes</div>
    <div class="feature-desc">Get a random joke</div>
</div>
""", unsafe_allow_html=True)
if st.button("Tell me a joke", key="joke"):
    st.success(f"😂 {pyjokes.get_joke()}")

# ===== M - Motivation =====
st.markdown("""
<div class="feature-card">
    <div class="feature-title">💪 M - Motivation</div>
    <div class="feature-desc">Get inspired</div>
</div>
""", unsafe_allow_html=True)
quotes = [
    "Believe you can and you're halfway there.",
    "The only way to do great work is to love what you do.",
    "Success is not final, failure is not fatal.",
    "The future belongs to those who believe in their dreams."
]
if st.button("Motivate me", key="motivate"):
    st.success(f"💪 {random.choice(quotes)}")

# ===== R - Random Number =====
st.markdown("""
<div class="feature-card">
    <div class="feature-title">🎲 R - Random Number</div>
    <div class="feature-desc">Generate a random number</div>
</div>
""", unsafe_allow_html=True)
if st.button("Generate Random Number", key="random"):
    st.success(f"🎲 {random.randint(1, 100)}")

# ============================================
# BOTTOM TABS
# ============================================

st.markdown("""
<div class="tabs">
    <div class="tab active">
        <span class="tab-icon">🏠</span>
        HOME
    </div>
    <div class="tab">
        <span class="tab-icon">💬</span>
        CHAT
    </div>
    <div class="tab">
        <span class="tab-icon">🎤</span>
        VOICE
    </div>
    <div class="tab">
        <span class="tab-icon">📺</span>
        YOUTUBE
    </div>
    <div class="tab">
        <span class="tab-icon">🎵</span>
        MUSIC
    </div>
    <div class="tab">
        <span class="tab-icon">⚙️</span>
        SETTINGS
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================
# STATUS BAR
# ============================================

st.markdown(f"""
<div class="status-bar">
    <span>🌐 ENG</span>
    <span>🇮🇳 IN</span>
    <span>📅 {datetime.datetime.now().strftime('%d-%m-%Y')}</span>
</div>
""", unsafe_allow_html=True)

# ============================================
# FOOTER
# ============================================

st.markdown("""
<div class="footer">
    ⚡ JARVIS AI | Neural Core v2.0 | Iron Man Edition
</div>
""", unsafe_allow_html=True)