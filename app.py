"""
Fighter Jets FAQ Chatbot — Indian Air Force Themed Flask Web App
CodeAlpha Internship Project
Run: python app.py → http://127.0.0.1:5000
"""

from flask import Flask, request, jsonify, render_template_string
from chatbot import FighterJetChatbot

app = Flask(__name__)
bot = FighterJetChatbot()

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>IAF Fighter Jets — FAQ Intelligence System</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Inter:wght@300;400;500&display=swap');

  :root {
    --saffron: #FF9933;
    --saffron-dark: #E6821A;
    --saffron-glow: rgba(255,153,51,0.18);
    --white: #F8F8F0;
    --iaf-green: #138808;
    --iaf-green-dark: #0d6606;
    --iaf-green-glow: rgba(19,136,8,0.15);
    --navy: #0a0f2e;
    --navy-mid: #111830;
    --navy-light: #1a2545;
    --navy-border: #1e2e5a;
    --chakra-blue: #000080;
    --gold: #C8A84B;
    --text-main: #e8eaf2;
    --text-dim: #7a8ab0;
  }

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    font-family: 'Inter', sans-serif;
    background: var(--navy);
    background-image:
      radial-gradient(ellipse at 15% 0%, rgba(255,153,51,0.07) 0%, transparent 45%),
      radial-gradient(ellipse at 85% 100%, rgba(19,136,8,0.07) 0%, transparent 45%),
      radial-gradient(ellipse at 50% 50%, rgba(0,0,128,0.12) 0%, transparent 70%);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 0 0 30px 0;
  }

  /* ── TOP FLAG STRIPE ── */
  .flag-stripe {
    width: 100%;
    display: flex;
    height: 5px;
  }
  .flag-stripe .s { flex: 1; }
  .flag-stripe .s1 { background: var(--saffron); }
  .flag-stripe .s2 { background: var(--white); }
  .flag-stripe .s3 { background: var(--iaf-green); }

  /* ── HEADER ── */
  .header {
    width: 100%;
    max-width: 820px;
    padding: 22px 20px 16px;
    display: flex;
    align-items: center;
    gap: 20px;
  }

  /* IAF Roundel */
  .roundel {
    flex-shrink: 0;
    width: 68px; height: 68px;
    border-radius: 50%;
    background: var(--chakra-blue);
    display: flex; align-items: center; justify-content: center;
    position: relative;
    box-shadow: 0 0 0 3px var(--white), 0 0 0 6px var(--saffron), 0 0 20px rgba(255,153,51,0.3);
    animation: roundelGlow 3s ease-in-out infinite;
  }
  @keyframes roundelGlow {
    0%,100% { box-shadow: 0 0 0 3px var(--white), 0 0 0 6px var(--saffron), 0 0 20px rgba(255,153,51,0.3); }
    50% { box-shadow: 0 0 0 3px var(--white), 0 0 0 6px var(--saffron), 0 0 35px rgba(255,153,51,0.5); }
  }
  .roundel svg { width: 38px; height: 38px; }

  .header-text { flex: 1; }
  .header-text h1 {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.65rem;
    font-weight: 700;
    color: var(--white);
    letter-spacing: 2px;
    text-transform: uppercase;
    line-height: 1.1;
  }
  .header-text h1 span { color: var(--saffron); }
  .header-text p {
    font-size: 0.72rem;
    color: var(--text-dim);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 5px;
  }

  .header-badges { display: flex; flex-direction: column; align-items: flex-end; gap: 5px; }
  .badge-pill {
    font-size: 10px;
    font-family: 'Rajdhani', sans-serif;
    letter-spacing: 1.5px;
    padding: 3px 10px;
    border-radius: 3px;
    font-weight: 600;
    text-transform: uppercase;
  }
  .badge-pill.saffron { background: rgba(255,153,51,0.15); color: var(--saffron); border: 1px solid rgba(255,153,51,0.3); }
  .badge-pill.green { background: rgba(19,136,8,0.15); color: #3dcc3d; border: 1px solid rgba(19,136,8,0.3); }

  /* ── DIVIDER ── */
  .divider {
    width: 100%; max-width: 820px;
    height: 1px;
    background: linear-gradient(to right, transparent, var(--saffron), var(--white), var(--iaf-green), transparent);
    margin-bottom: 16px;
    opacity: 0.4;
  }

  /* ── CHAT BOX ── */
  .chat-box {
    width: calc(100% - 32px);
    max-width: 820px;
    background: var(--navy-mid);
    border: 1px solid var(--navy-border);
    border-radius: 10px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    height: 62vh;
    box-shadow: 0 4px 60px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.04);
  }

  /* chat header bar */
  .chat-header {
    background: var(--navy-light);
    border-bottom: 1px solid var(--navy-border);
    padding: 10px 16px;
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .live-dot {
    width: 8px; height: 8px; border-radius: 50%;
    background: var(--iaf-green);
    box-shadow: 0 0 6px var(--iaf-green);
    animation: livePulse 1.8s infinite;
  }
  @keyframes livePulse { 0%,100%{opacity:1} 50%{opacity:0.3} }
  .chat-header-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 0.82rem;
    color: var(--text-dim);
    letter-spacing: 2px;
    text-transform: uppercase;
  }
  .chat-header-right {
    margin-left: auto;
    display: flex; gap: 5px;
  }
  .win-dot { width: 10px; height: 10px; border-radius: 50%; }
  .win-dot.s { background: var(--saffron); opacity: 0.7; }
  .win-dot.w { background: #666; opacity: 0.5; }
  .win-dot.g { background: var(--iaf-green); opacity: 0.7; }

  /* messages */
  .messages {
    flex: 1;
    overflow-y: auto;
    padding: 18px 18px 10px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    scrollbar-width: thin;
    scrollbar-color: var(--navy-border) transparent;
  }
  .messages::-webkit-scrollbar { width: 3px; }
  .messages::-webkit-scrollbar-thumb { background: var(--navy-border); border-radius: 4px; }

  .msg { display: flex; flex-direction: column; max-width: 80%; }
  .msg.user { align-self: flex-end; align-items: flex-end; }
  .msg.bot  { align-self: flex-start; align-items: flex-start; }

  .msg-label {
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 4px;
    font-family: 'Rajdhani', sans-serif;
    font-weight: 600;
  }
  .user .msg-label { color: var(--saffron); }
  .bot  .msg-label { color: var(--iaf-green); }

  .bubble {
    padding: 11px 16px;
    border-radius: 8px;
    font-size: 0.875rem;
    line-height: 1.65;
  }
  .user .bubble {
    background: linear-gradient(135deg, #1c2a10, #1a3510);
    border: 1px solid rgba(19,136,8,0.35);
    border-bottom-right-radius: 2px;
    color: #d4f0d4;
  }
  .bot .bubble {
    background: linear-gradient(135deg, #131c35, #0f1828);
    border: 1px solid var(--navy-border);
    border-bottom-left-radius: 2px;
    color: var(--text-main);
  }

  .match-badge {
    font-size: 10.5px;
    margin-top: 5px;
    padding: 2px 10px;
    border-radius: 3px;
    font-family: 'Rajdhani', sans-serif;
    letter-spacing: 1px;
    border: 1px solid rgba(255,153,51,0.2);
    background: rgba(255,153,51,0.06);
    color: rgba(255,153,51,0.7);
  }

  /* suggestion chips */
  .chips {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    padding: 8px 18px 10px;
    border-top: 1px solid var(--navy-border);
    background: rgba(0,0,0,0.15);
  }
  .chip {
    font-size: 11.5px;
    padding: 5px 13px;
    border-radius: 4px;
    border: 1px solid var(--navy-border);
    background: transparent;
    color: var(--text-dim);
    cursor: pointer;
    transition: all 0.15s;
    font-family: 'Rajdhani', sans-serif;
    font-weight: 500;
    letter-spacing: 0.5px;
    white-space: nowrap;
  }
  .chip:hover {
    border-color: var(--saffron);
    color: var(--saffron);
    background: var(--saffron-glow);
  }

  /* input */
  .input-area {
    padding: 12px 16px;
    border-top: 1px solid var(--navy-border);
    background: var(--navy-light);
    display: flex;
    gap: 8px;
    align-items: center;
  }
  .input-area input {
    flex: 1;
    background: var(--navy);
    border: 1px solid var(--navy-border);
    border-radius: 6px;
    padding: 10px 14px;
    color: var(--text-main);
    font-family: 'Inter', sans-serif;
    font-size: 0.875rem;
    outline: none;
    transition: border-color 0.15s;
  }
  .input-area input::placeholder { color: var(--text-dim); }
  .input-area input:focus { border-color: var(--saffron); }

  .send-btn {
    background: linear-gradient(135deg, var(--saffron-dark), var(--saffron));
    border: none;
    border-radius: 6px;
    padding: 10px 22px;
    color: #fff;
    font-family: 'Rajdhani', sans-serif;
    font-size: 0.9rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    cursor: pointer;
    transition: all 0.15s;
    box-shadow: 0 2px 12px rgba(255,153,51,0.25);
  }
  .send-btn:hover { transform: translateY(-1px); box-shadow: 0 4px 18px rgba(255,153,51,0.4); }
  .send-btn:active { transform: translateY(0); }

  /* typing */
  .typing-dot {
    display: inline-block; width: 6px; height: 6px;
    border-radius: 50%; background: var(--saffron);
    margin: 0 2px; opacity: 0.6;
    animation: tdot 1.1s infinite;
  }
  .typing-dot:nth-child(2) { animation-delay: 0.18s; background: white; }
  .typing-dot:nth-child(3) { animation-delay: 0.36s; background: var(--iaf-green); }
  @keyframes tdot { 0%,80%,100%{transform:translateY(0);opacity:0.4} 40%{transform:translateY(-5px);opacity:1} }

  /* ── FOOTER ── */
  .footer {
    margin-top: 14px;
    font-size: 10.5px;
    color: var(--text-dim);
    letter-spacing: 1.5px;
    text-transform: uppercase;
    text-align: center;
    font-family: 'Rajdhani', sans-serif;
    opacity: 0.6;
  }
  .footer span { color: var(--saffron); }

  /* bottom flag stripe */
  .flag-stripe-bottom {
    margin-top: 18px;
    width: 100%; max-width: 820px;
    height: 3px;
    background: linear-gradient(to right, var(--saffron) 33.3%, var(--white) 33.3%, var(--white) 66.6%, var(--iaf-green) 66.6%);
    border-radius: 2px;
    opacity: 0.5;
  }
</style>
</head>
<body>

<!-- Top Tiranga stripe -->
<div class="flag-stripe">
  <div class="s s1"></div>
  <div class="s s2"></div>
  <div class="s s3"></div>
</div>

<!-- Header -->
<div class="header">
  <!-- IAF Roundel with Ashoka Chakra SVG -->
  <div class="roundel">
    <svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
      <!-- Outer orange ring -->
      <circle cx="50" cy="50" r="48" fill="#FF9933"/>
      <!-- White ring -->
      <circle cx="50" cy="50" r="36" fill="white"/>
      <!-- Blue center -->
      <circle cx="50" cy="50" r="24" fill="#000080"/>
      <!-- Chakra spokes (24 spokes) -->
      <g stroke="white" stroke-width="1.2" opacity="0.9">
        <line x1="50" y1="28" x2="50" y2="22"/>
        <line x1="56.2" y1="28.9" x2="58.7" y2="23.5"/>
        <line x1="61.1" y1="32" x2="65.5" y2="28.3"/>
        <line x1="63" y1="37" x2="68.5" y2="35.5"/>
        <line x1="62" y1="42.5" x2="67.8" y2="43.5"/>
        <line x1="58.5" y1="47" x2="63.5" y2="50"/>
        <line x1="53.1" y1="49.8" x2="56.5" y2="54.8"/>
        <line x1="46.9" y1="49.8" x2="43.5" y2="54.8"/>
        <line x1="41.5" y1="47" x2="36.5" y2="50"/>
        <line x1="38" y1="42.5" x2="32.2" y2="43.5"/>
        <line x1="37" y1="37" x2="31.5" y2="35.5"/>
        <line x1="38.9" y1="32" x2="34.5" y2="28.3"/>
        <line x1="43.8" y1="28.9" x2="41.3" y2="23.5"/>
        <line x1="50" y1="72" x2="50" y2="78"/>
        <line x1="56.2" y1="71.1" x2="58.7" y2="76.5"/>
        <line x1="61.1" y1="68" x2="65.5" y2="71.7"/>
        <line x1="63" y1="63" x2="68.5" y2="64.5"/>
        <line x1="62" y1="57.5" x2="67.8" y2="56.5"/>
        <line x1="43.8" y1="71.1" x2="41.3" y2="76.5"/>
        <line x1="38.9" y1="68" x2="34.5" y2="71.7"/>
        <line x1="37" y1="63" x2="31.5" y2="64.5"/>
        <line x1="38" y1="57.5" x2="32.2" y2="56.5"/>
      </g>
      <!-- Center dot -->
      <circle cx="50" cy="50" r="4" fill="white"/>
    </svg>
  </div>

  <div class="header-text">
    <h1>भारतीय वायु सेना · <span>IAF</span></h1>
    <p>Fighter Jets · FAQ Intelligence System · Powered by NLP</p>
  </div>

  <div class="header-badges">
    <div class="badge-pill saffron">Touch the Sky with Glory</div>
    <div class="badge-pill green">● System Active</div>
  </div>
</div>

<div class="divider"></div>

<!-- Chat Box -->
<div class="chat-box">
  <div class="chat-header">
    <div class="live-dot"></div>
    <span class="chat-header-title">Intelligence Terminal · 30 FAQs Loaded</span>
    <div class="chat-header-right">
      <div class="win-dot s"></div>
      <div class="win-dot w"></div>
      <div class="win-dot g"></div>
    </div>
  </div>

  <div class="messages" id="messages">
    <div class="msg bot">
      <div class="msg-label">IAF System</div>
      <div class="bubble">
        🇮🇳 <strong>Jai Hind!</strong> Welcome to the Indian Air Force Fighter Jets FAQ System.<br><br>
        Ask me about IAF jets like <strong>Tejas, Su-30MKI, Rafale</strong> — or any topic on fighter jet speed, stealth, weapons, pilot training, and more. I have intel on <strong>30 classified topics</strong>.
      </div>
    </div>
  </div>

  <!-- Suggestion chips -->
  <div class="chips" id="chips">
    <div class="chip" onclick="sendQ(this.innerText)">India's fighter jets</div>
    <div class="chip" onclick="sendQ(this.innerText)">What is Tejas?</div>
    <div class="chip" onclick="sendQ(this.innerText)">Rafale fighter jet</div>
    <div class="chip" onclick="sendQ(this.innerText)">Fastest jet in world</div>
    <div class="chip" onclick="sendQ(this.innerText)">Stealth technology</div>
    <div class="chip" onclick="sendQ(this.innerText)">Become a fighter pilot</div>
    <div class="chip" onclick="sendQ(this.innerText)">F-22 vs F-35</div>
    <div class="chip" onclick="sendQ(this.innerText)">What is afterburner?</div>
  </div>

  <!-- Input -->
  <div class="input-area">
    <input id="inp" placeholder="Enter your query about fighter jets..." onkeydown="if(event.key==='Enter') send()" autocomplete="off"/>
    <button class="send-btn" onclick="send()">Fire ✈</button>
  </div>
</div>

<div class="flag-stripe-bottom"></div>

<div class="footer">
  CodeAlpha Internship Project · <span>NLP + Cosine Similarity</span> · Indian Air Force Theme
</div>

<script>
function sendQ(t) { document.getElementById('inp').value = t; send(); }

async function send() {
  const inp = document.getElementById('inp');
  const q = inp.value.trim();
  if (!q) return;
  inp.value = '';
  document.getElementById('chips').style.display = 'none';

  addMsg('user', q);
  const tid = showTyping();

  try {
    const res = await fetch('/ask', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({question: q})
    });
    const data = await res.json();
    removeTyping(tid);
    addMsg('bot', data.answer, data.score, data.matched_question);
  } catch {
    removeTyping(tid);
    addMsg('bot', '⚠️ Connection lost. Ensure the Flask server is running on port 5000.');
  }
}

function addMsg(role, text, score, matched) {
  const msgs = document.getElementById('messages');
  const div = document.createElement('div');
  div.className = 'msg ' + role;
  const label = role === 'user' ? 'Operator' : 'IAF System';
  let badge = '';
  if (score !== undefined && matched && score > 0) {
    const pct = Math.round(score * 100);
    badge = `<div class="match-badge">▸ Matched: "${matched.substring(0,52)}..." · ${pct}% similarity</div>`;
  }
  div.innerHTML = `<div class="msg-label">${label}</div><div class="bubble">${text}</div>${badge}`;
  msgs.appendChild(div);
  msgs.scrollTop = msgs.scrollHeight;
}

function showTyping() {
  const msgs = document.getElementById('messages');
  const div = document.createElement('div');
  const id = 'typing-' + Date.now();
  div.id = id; div.className = 'msg bot';
  div.innerHTML = `<div class="msg-label">IAF System</div><div class="bubble"><span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span></div>`;
  msgs.appendChild(div);
  msgs.scrollTop = msgs.scrollHeight;
  return id;
}

function removeTyping(id) {
  const el = document.getElementById(id);
  if (el) el.remove();
}
</script>
</body>
</html>"""


@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "").strip()
    if not question:
        return jsonify({"answer": "Please ask a question.", "score": 0})
    answer, score, matched_q = bot.get_response(question)
    return jsonify({
        "answer": answer,
        "score": round(score, 4),
        "matched_question": matched_q or ""
    })

if __name__ == "__main__":
    print("\n🇮🇳 Jai Hind! Starting IAF FAQ Chatbot...")
    print("   Open → http://127.0.0.1:5000\n")
    app.run(debug=True, port=5000)