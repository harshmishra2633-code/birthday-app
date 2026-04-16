import streamlit as st
import random
import time

st.set_page_config(page_title="Happy Birthday! 🎂", layout="centered", page_icon="🎂")

# ── session state init ──────────────────────────────────────────────────────
if "page" not in st.session_state:
    st.session_state.page = 1
if "candles_blown" not in st.session_state:
    st.session_state.candles_blown = False
if "wish_shown" not in st.session_state:
    st.session_state.wish_shown = False

# ── shared CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
  /* ── global background ── */
  .stApp {
    background: linear-gradient(160deg, #fff0fa 0%, #f5f0ff 50%, #f0f8ff 100%) !important;
    background-attachment: fixed !important;
  }

  /* ── hide streamlit chrome ── */
  #MainMenu, footer, header { visibility: hidden; }
  .block-container { padding-top: 1.5rem !important; }

  /* ── floating hearts ── */
  .hearts-bg {
    position: fixed; inset: 0; pointer-events: none;
    z-index: 0; overflow: hidden;
  }
  .hrt {
    position: absolute; bottom: -5%;
    animation: floatUp 7s linear infinite;
    opacity: 0.18; font-size: 20px;
  }
  @keyframes floatUp {
    0%   { transform: translateY(0) rotate(0deg);   opacity: 0.18; }
    100% { transform: translateY(-110vh) rotate(20deg); opacity: 0; }
  }

  /* ── tag pill ── */
  .tag {
    display: inline-block;
    background: linear-gradient(90deg, #ff6eb4, #c084fc);
    color: #fff; font-size: 11px; font-weight: 600;
    letter-spacing: 2px; text-transform: uppercase;
    padding: 5px 18px; border-radius: 20px;
    margin-bottom: 1rem;
  }

  /* ── gradient heading ── */
  .grad-title {
    font-size: clamp(2rem, 6vw, 3rem);
    font-weight: 700; line-height: 1.25;
    background: linear-gradient(90deg, #ff6eb4, #c084fc, #60a5fa);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; text-align: center;
    margin-bottom: .6rem;
  }
  .sub-text {
    font-size: 1.05rem; color: #666;
    text-align: center; line-height: 1.7;
    margin-bottom: 1.6rem;
  }

  /* ── pulsing ring (page 1) ── */
  .pulse-ring {
    width: 130px; height: 130px; border-radius: 50%;
    background: linear-gradient(135deg, #ff6eb4, #ff9a5c, #ffd93d);
    display: flex; align-items: center; justify-content: center;
    font-size: 56px; margin: 0 auto 1.4rem;
    animation: spinPulse 2.8s ease-in-out infinite;
    box-shadow: 0 0 0 0 rgba(255,110,180,.4);
  }
  @keyframes spinPulse {
    0%,100% { transform: scale(1);    box-shadow: 0 0 0 0  rgba(255,110,180,.5); }
    50%      { transform: scale(1.08); box-shadow: 0 0 0 20px rgba(255,110,180,0); }
  }

  /* ── cake (page 2) ── */
  .cake-wrap {
    font-size: 56px; line-height: 1.2; text-align: center;
    animation: cakeBounce 1.6s ease-in-out infinite;
    margin: .4rem 0 .8rem;
  }
  @keyframes cakeBounce {
    0%,100% { transform: translateY(0); }
    50%      { transform: translateY(-10px); }
  }
  .candle-row {
    font-size: 36px; text-align: center;
    display: flex; justify-content: center; gap: 6px;
  }

  /* ── wish box ── */
  .wish-box {
    background: linear-gradient(135deg, #fff0fa, #f0f4ff);
    border: 1.5px solid #ddc6ff; border-radius: 16px;
    padding: 1.1rem 1.4rem; font-size: 15px;
    color: #444; line-height: 1.7;
    animation: fadeUp .6s ease;
    margin: .8rem 0;
  }
  @keyframes fadeUp {
    from { opacity:0; transform:translateY(12px); }
    to   { opacity:1; transform:translateY(0); }
  }

  /* ── message card (page 3) ── */
  .msg-card {
    background: linear-gradient(135deg, #fff7fb, #f0f4ff, #fff8f0);
    border: 1px solid #e3d0ff; border-radius: 20px;
    padding: 1.6rem 1.8rem; text-align: left;
    font-size: 15px; color: #333; line-height: 1.8;
  }
  .msg-card p { margin-bottom: .9rem; }
  .msg-card p:last-child { margin-bottom: 0; color: #c084fc; font-weight: 600; font-size: 17px; }

  /* ── heartbeat emoji ── */
  .heartbeat {
    font-size: 60px; text-align: center;
    animation: hb 1.2s ease-in-out infinite;
    display: block; margin-bottom: .8rem;
  }
  @keyframes hb {
    0%,100% { transform: scale(1); }
    14%     { transform: scale(1.18); }
    28%     { transform: scale(1); }
    42%     { transform: scale(1.12); }
    70%     { transform: scale(1); }
  }

  /* ── ticker hearts ── */
  .ticker {
    display: flex; justify-content: center; gap: 10px;
    font-size: 24px; margin-top: 1rem;
    animation: fadeUp 1s ease .4s both;
  }

  /* ── step dots ── */
  .dots {
    display: flex; justify-content: center; gap: 10px;
    margin-bottom: 1.4rem;
  }
  .dot {
    width: 10px; height: 10px; border-radius: 50%;
    background: #ddc6ff; transition: all .3s;
  }
  .dot.on {
    background: linear-gradient(135deg, #ff6eb4, #c084fc);
    transform: scale(1.35);
  }

  /* ── buttons ── */
  .stButton > button {
    border-radius: 40px !important;
    font-weight: 500 !important;
    font-size: 15px !important;
    padding: 0.55rem 1.8rem !important;
    transition: transform .15s, box-shadow .15s !important;
  }
  .stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 22px rgba(0,0,0,.12) !important;
  }
</style>
""", unsafe_allow_html=True)

# ── floating hearts (always visible) ───────────────────────────────────────
heart_emojis = ["♥", "♡", "✦", "✿", "★", "❀"]
colors = ["#ff6eb4","#c084fc","#60a5fa","#ffd93d","#f97316","#34d399","#f472b6"]
hearts_html = '<div class="hearts-bg">'
for i in range(22):
    em  = heart_emojis[i % len(heart_emojis)]
    col = colors[i % len(colors)]
    lft = random.randint(2, 97)
    delay = round(random.uniform(0, 7), 2)
    dur   = round(random.uniform(4, 9), 2)
    sz    = random.randint(14, 22)
    hearts_html += (
        f'<span class="hrt" style="left:{lft}%;color:{col};'
        f'font-size:{sz}px;animation-delay:{delay}s;animation-duration:{dur}s;">'
        f'{em}</span>'
    )
hearts_html += "</div>"
st.markdown(hearts_html, unsafe_allow_html=True)

# ── step dots ───────────────────────────────────────────────────────────────
p = st.session_state.page
dots_html = '<div class="dots">'
for i in range(1, 4):
    cls = "dot on" if i == p else "dot"
    dots_html += f'<div class="{cls}"></div>'
dots_html += "</div>"
st.markdown(dots_html, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# PAGE 1 — SUSPENSE
# ════════════════════════════════════════════════════════════════════════════
if st.session_state.page == 1:
    st.markdown('<div class="pulse-ring">✨</div>', unsafe_allow_html=True)
    st.markdown('<div style="text-align:center"><span class="tag">something special</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="grad-title">Today is a very<br>special day…</div>', unsafe_allow_html=True)
    st.markdown("""
    <p class="sub-text">
      Someone out there is thinking of you,<br>
      and this little corner of the internet is<br>
      <em>just for you</em> today. 🌸
    </p>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Find out what it is →", use_container_width=True, type="primary"):
            st.session_state.page = 2
            st.rerun()

# ════════════════════════════════════════════════════════════════════════════
# PAGE 2 — CAKE & CANDLES
# ════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == 2:
    st.markdown('<div style="text-align:center"><span class="tag">make a wish</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="grad-title">Happy Birthday! 🎉</div>', unsafe_allow_html=True)

    if not st.session_state.candles_blown:
        candles = "🕯️ 🕯️ 🕯️ 🕯️ 🕯️"
    else:
        candles = "💨 &nbsp; 💨 &nbsp; 💨 &nbsp; 💨 &nbsp; 💨"

    st.markdown(
        f'<div class="candle-row">{candles}</div>'
        '<div class="cake-wrap">🎂🎂🎂<br>🍰🍰🍰🍰</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <p class="sub-text">
      Close your eyes, make a wish,<br>then blow out the candles!
    </p>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if not st.session_state.candles_blown:
            if st.button("💨 Blow out the candles!", use_container_width=True, type="primary"):
                st.session_state.candles_blown = True
                st.balloons()
                st.session_state.wish_shown = True
                st.rerun()
        else:
            st.markdown("""
            <div class="wish-box">
              <strong style="color:#c084fc;">✨ Your wish has been sent to the universe!</strong><br><br>
              May every single one of your dreams come true today and every day after.
              You deserve all of it — the joy, the love, the adventures still to come. 🌠
            </div>
            """, unsafe_allow_html=True)
            if st.button("Read your message 💌", use_container_width=True, type="primary"):
                st.session_state.page = 3
                st.rerun()

# ════════════════════════════════════════════════════════════════════════════
# PAGE 3 — MESSAGE
# ════════════════════════════════════════════════════════════════════════════
elif st.session_state.page == 3:
    st.balloons()

    st.markdown('<span class="heartbeat">💖</span>', unsafe_allow_html=True)
    st.markdown('<div style="text-align:center"><span class="tag">from the heart</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="grad-title">Here\'s to <em>you</em></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="msg-card">
      <p>Today must have been such a beautiful, full day — and you deserved every single moment of it.
      I hope you woke up feeling that quiet magic that birthdays carry, the one that whispers
      <em>"today is yours."</em></p>

      <p>I hope there was laughter that made your sides hurt, warmth from the people who love you,
      and at least one moment where you stopped and thought —
      <em>"yes, this is a good life."</em></p>

      <p>You are someone rare. The kind of person who makes the world feel a little softer just by
      being in it. Never stop being exactly, wonderfully you.</p>

      <p>As you step into this new year of your life, may it be your boldest, brightest, most beautiful
      one yet. May every door you knock on open wide. May the things you've been working toward
      start falling into place. And may you always, always know how deeply loved you are.</p>

      <p>Happy Birthday. 🎂 ✨ 💫</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="ticker">
      <span>🎈</span><span>🌸</span><span>💜</span><span>✨</span>
      <span>🎉</span><span>💖</span><span>🌟</span><span>🎊</span>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎂 Celebrate again!", use_container_width=True):
            st.session_state.page = 1
            st.session_state.candles_blown = False
            st.session_state.wish_shown = False
            st.rerun()
