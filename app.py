import streamlit as st
import os
import json
import random
from datetime import datetime

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="InterviewIQ",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── GLOBAL CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

:root {
  --bg:        #020d0e;
  --bg2:       #061518;
  --bg3:       #0a2124;
  --teal:      #0d7a82;
  --teal2:     #14a8b0;
  --teal3:     #1dd5e0;
  --accent:    #00f5d4;
  --text:      #d4eff2;
  --muted:     #6b9fa3;
  --border:    rgba(13,122,130,0.35);
  --glow:      0 0 24px rgba(0,245,212,0.18);
  --glow2:     0 0 48px rgba(0,245,212,0.12);
  --radius:    14px;
  --transition: 0.35s cubic-bezier(0.4,0,0.2,1);
}

*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; }

.stApp {
  background: var(--bg) !important;
  font-family: 'DM Sans', sans-serif;
  color: var(--text);
}

#MainMenu, footer, header, .stDeployButton,
[data-testid="stToolbar"], [data-testid="stDecoration"] { display:none !important; }

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg2); }
::-webkit-scrollbar-thumb { background: var(--teal); border-radius: 3px; }

h1,h2,h3,h4 { font-family: 'Syne', sans-serif; }

/* HERO */
.hero {
  position: relative; min-height: 88vh;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  text-align: center; padding: 4rem 2rem 5rem; overflow: hidden;
}
.hero::before {
  content: ''; position: absolute; inset: 0;
  background:
    radial-gradient(ellipse 70% 50% at 50% 30%, rgba(13,122,130,0.22) 0%, transparent 70%),
    radial-gradient(ellipse 40% 40% at 20% 80%, rgba(0,245,212,0.07) 0%, transparent 60%);
  pointer-events: none;
}
.hero-grid {
  position: absolute; inset: 0;
  background-image: linear-gradient(rgba(13,122,130,0.06) 1px, transparent 1px),
    linear-gradient(90deg, rgba(13,122,130,0.06) 1px, transparent 1px);
  background-size: 60px 60px;
}
.hero-content { position: relative; z-index: 1; max-width: 860px; }

.badge {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 8px 18px; background: rgba(13,122,130,0.18);
  border: 1px solid var(--border); border-radius: 100px;
  font-size: 0.78rem; font-weight: 500; color: var(--teal3);
  letter-spacing: 0.08em; text-transform: uppercase;
  margin-bottom: 2rem; backdrop-filter: blur(8px);
}
.hero-title {
  font-size: clamp(2.8rem, 6vw, 5rem); font-weight: 800;
  line-height: 1.05; color: #fff; margin-bottom: 1.5rem;
  letter-spacing: -0.03em;
}
.hero-title span { color: var(--accent); }
.hero-sub {
  font-size: 1.1rem; color: var(--muted);
  max-width: 580px; margin: 0 auto 2.8rem;
  line-height: 1.7; font-weight: 300;
}
.role-pills {
  display: flex; flex-wrap: wrap; gap: 10px;
  justify-content: center; margin-bottom: 3rem;
}
.role-pill {
  padding: 8px 20px; border: 1px solid var(--border);
  border-radius: 100px; font-size: 0.82rem; color: var(--muted);
  background: rgba(10,33,36,0.6); backdrop-filter: blur(6px);
  transition: var(--transition);
}
.role-pill:hover {
  border-color: var(--teal3); color: var(--teal3);
  background: rgba(13,122,130,0.18); transform: translateY(-2px);
  box-shadow: var(--glow);
}

/* CARDS */
.cards-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px; margin-top: 3rem;
}
.card {
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 2rem;
  transition: var(--transition); position: relative; overflow: hidden;
}
.card::before {
  content: ''; position: absolute; top: 0; left: 0; right: 0;
  height: 2px; background: linear-gradient(90deg, transparent, var(--teal3), transparent);
  opacity: 0; transition: var(--transition);
}
.card:hover {
  border-color: rgba(29,213,224,0.4); transform: translateY(-6px);
  box-shadow: 0 20px 60px rgba(0,0,0,0.4), var(--glow2);
  background: var(--bg3);
}
.card:hover::before { opacity: 1; }
.card-icon {
  width: 48px; height: 48px; background: rgba(13,122,130,0.25);
  border: 1px solid var(--border); border-radius: 12px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.4rem; margin-bottom: 1.2rem; transition: var(--transition);
}
.card:hover .card-icon {
  background: rgba(13,122,130,0.45); border-color: var(--teal3);
  box-shadow: 0 0 20px rgba(0,245,212,0.2);
}
.card-title { font-family: 'Syne',sans-serif; font-size:1.05rem; font-weight:700; color:#fff; margin-bottom:0.5rem; }
.card-text { font-size:0.88rem; color:var(--muted); line-height:1.65; }

/* STEPS */
.steps-grid {
  display: grid; grid-template-columns: repeat(3,1fr);
  gap: 30px; margin-top: 3rem; position: relative;
}
.steps-grid::before {
  content: ''; position: absolute; top:36px;
  left:calc(16.66% + 15px); right:calc(16.66% + 15px); height:1px;
  background: linear-gradient(90deg, var(--teal),var(--teal3),var(--teal)); opacity:0.35;
}
.step { text-align:center; }
.step-num {
  width:72px; height:72px; background: linear-gradient(135deg,var(--teal),var(--teal2));
  border-radius:18px; display:flex; align-items:center; justify-content:center;
  font-family:'Syne',sans-serif; font-size:1.3rem; font-weight:800; color:#fff;
  margin:0 auto 1.5rem; box-shadow:0 8px 32px rgba(13,122,130,0.4); transition:var(--transition);
}
.step:hover .step-num { transform:translateY(-4px) scale(1.05); box-shadow:0 16px 48px rgba(13,122,130,0.6),var(--glow); }
.step-title { font-family:'Syne',sans-serif; font-size:1.1rem; font-weight:700; color:#fff; margin-bottom:0.5rem; }
.step-text { font-size:0.86rem; color:var(--muted); line-height:1.6; }

/* CTA */
.cta-banner {
  background: linear-gradient(135deg,var(--bg3) 0%,rgba(13,122,130,0.15) 100%);
  border:1px solid var(--border); border-radius:20px; padding:4rem 3rem;
  text-align:center; position:relative; overflow:hidden; margin:2rem 0 4rem;
}
.cta-banner::before {
  content:''; position:absolute; inset:0;
  background:radial-gradient(ellipse 60% 80% at 50% 50%,rgba(0,245,212,0.07) 0%,transparent 70%);
}

/* SUMMARY BOX */
.session-summary {
  background:var(--bg2); border:1px solid var(--border); border-radius:var(--radius);
  padding:1.5rem 2rem; margin:1.5rem 0;
  display:grid; grid-template-columns:1fr 1fr; gap:1rem;
}
.sum-item label { font-size:0.75rem; color:var(--muted); text-transform:uppercase; letter-spacing:0.08em; }
.sum-item span { font-weight:600; color:#fff; display:block; margin-top:2px; }

/* PROGRESS */
.progress-bar-wrap { background:var(--bg2); border-radius:100px; height:6px; margin-bottom:2.5rem; overflow:hidden; }
.progress-bar-fill {
  height:100%; background:linear-gradient(90deg,var(--teal),var(--accent));
  border-radius:100px; transition:width 0.6s ease; box-shadow:0 0 12px rgba(0,245,212,0.5);
}

/* DIFF BADGES */
.diff-badge { display:inline-flex; align-items:center; gap:6px; padding:5px 14px; border-radius:100px; font-size:0.75rem; font-weight:600; margin-bottom:1.5rem; }
.diff-easy   { background:rgba(16,185,129,0.15); color:#10b981; border:1px solid rgba(16,185,129,0.3); }
.diff-medium { background:rgba(245,158,11,0.15); color:#f59e0b; border:1px solid rgba(245,158,11,0.3); }
.diff-hard   { background:rgba(239,68,68,0.15); color:#ef4444; border:1px solid rgba(239,68,68,0.3); }

/* FEEDBACK */
.feedback-card {
  background:var(--bg2); border:1px solid var(--border); border-radius:var(--radius);
  padding:2rem; margin-top:1.5rem;
}
.score-circle {
  width:80px; height:80px; border-radius:50%;
  display:flex; align-items:center; justify-content:center;
  font-family:'Syne',sans-serif; font-size:1.6rem; font-weight:800; margin:0 auto 1.5rem;
}
.score-high { background:rgba(16,185,129,0.2); color:#10b981; border:2px solid #10b981; box-shadow:0 0 24px rgba(16,185,129,0.3); }
.score-mid  { background:rgba(245,158,11,0.2); color:#f59e0b; border:2px solid #f59e0b; box-shadow:0 0 24px rgba(245,158,11,0.3); }
.score-low  { background:rgba(239,68,68,0.2); color:#ef4444; border:2px solid #ef4444; box-shadow:0 0 24px rgba(239,68,68,0.3); }

/* DASHBOARD */
.dash-stats { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin-bottom:2rem; }
.stat-card {
  background:var(--bg2); border:1px solid var(--border); border-radius:var(--radius);
  padding:1.5rem; text-align:center; transition:var(--transition);
}
.stat-card:hover { border-color:rgba(29,213,224,0.4); transform:translateY(-4px); box-shadow:var(--glow2); }
.stat-icon { font-size:1.5rem; margin-bottom:0.75rem; }
.stat-value { font-family:'Syne',sans-serif; font-size:2rem; font-weight:800; color:#fff; }
.stat-label { font-size:0.78rem; color:var(--muted); margin-top:0.25rem; }

/* SESSION CARDS */
.session-card {
  background:var(--bg2); border:1px solid var(--border); border-radius:var(--radius);
  padding:1.2rem 1.5rem; margin-bottom:12px; transition:var(--transition);
}
.session-card:hover { border-color:rgba(29,213,224,0.35); transform:translateX(4px); box-shadow:var(--glow2); }

/* SECTION */
.section { padding:5rem 2rem; max-width:1100px; margin:0 auto; }
.section-label { font-size:0.75rem; font-weight:600; letter-spacing:0.15em; text-transform:uppercase; color:var(--teal3); margin-bottom:1rem; }
.section-title { font-size:clamp(1.8rem,3.5vw,2.8rem); font-weight:700; color:#fff; margin-bottom:1rem; letter-spacing:-0.02em; }
.section-sub { font-size:1rem; color:var(--muted); max-width:520px; line-height:1.7; }
.divider { height:1px; background:linear-gradient(90deg,transparent,var(--border),transparent); margin:2rem 0; }

/* TIP BOX */
.tip-box {
  background:rgba(13,122,130,0.1); border:1px solid rgba(13,122,130,0.3);
  border-radius:10px; padding:1rem 1.2rem; font-size:0.85rem; color:var(--muted);
  margin-bottom:1.5rem; display:flex; gap:10px; align-items:flex-start;
}

/* STREAMLIT OVERRIDES */
.stTextArea textarea {
  background:var(--bg2) !important; border:1px solid var(--border) !important;
  border-radius:var(--radius) !important; color:var(--text) !important;
  font-family:'DM Sans',sans-serif !important; font-size:0.95rem !important;
  padding:1rem !important; transition:var(--transition) !important;
}
.stTextArea textarea:focus {
  border-color:var(--teal3) !important;
  box-shadow:0 0 0 3px rgba(0,245,212,0.15) !important;
  outline:none !important;
}
.stButton > button {
  background:linear-gradient(135deg,var(--teal) 0%,var(--teal2) 100%) !important;
  color:#fff !important; border:none !important; border-radius:100px !important;
  padding:14px 32px !important; font-family:'Syne',sans-serif !important;
  font-size:0.95rem !important; font-weight:600 !important;
  transition:var(--transition) !important;
  box-shadow:0 4px 24px rgba(13,122,130,0.4) !important;
}
.stButton > button:hover { transform:translateY(-3px) !important; box-shadow:0 8px 40px rgba(13,122,130,0.6) !important; }
.stSelectbox>div>div { background:var(--bg2) !important; border:1px solid var(--border) !important; border-radius:var(--radius) !important; color:var(--text) !important; }
[data-testid="stSidebar"] { background:var(--bg2) !important; border-right:1px solid var(--border) !important; }

/* ANIMATIONS */
@keyframes fadeInUp { from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:translateY(0)} }
.fade-in   { animation:fadeInUp 0.6s ease forwards; }
.fade-in-1 { animation:fadeInUp 0.6s 0.1s ease both; }
.fade-in-2 { animation:fadeInUp 0.6s 0.2s ease both; }
.fade-in-3 { animation:fadeInUp 0.6s 0.3s ease both; }

/* NAVBAR */
.navbar {
  display:flex; align-items:center; justify-content:space-between;
  padding:1.2rem 2.5rem; background:rgba(2,13,14,0.9); backdrop-filter:blur(12px);
  border-bottom:1px solid var(--border);
}
.nav-logo {
  display:flex; align-items:center; gap:10px;
  font-family:'Syne',sans-serif; font-size:1.2rem; font-weight:800; color:#fff;
}
.nav-logo-icon {
  width:36px; height:36px; background:linear-gradient(135deg,var(--teal),var(--teal2));
  border-radius:10px; display:flex; align-items:center; justify-content:center;
  font-size:1.1rem; box-shadow:0 4px 16px rgba(13,122,130,0.5);
}
</style>
""", unsafe_allow_html=True)

# ── SESSION STATE ─────────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "page": "home", "role": "Frontend Developer", "level": "Mid-Level (2–5 years)",
        "interview_type": "Technical", "num_questions": 5,
        "questions": [], "current_q": 0, "answers": [], "feedbacks": [],
        "scores": [], "difficulties": [], "sessions": [], "api_key": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ── AI FUNCTIONS ──────────────────────────────────────────────────────────────
def get_client():
    try:
        from openai import OpenAI
        key = st.session_state.get("api_key","") or os.environ.get("OPENAI_API_KEY","")
        if key: return OpenAI(api_key=key)
    except ImportError:
        pass
    return None

QUESTION_BANK = {
    "Frontend Developer": [
        "Explain the virtual DOM and how it improves React performance.",
        "What are CSS custom properties and how do they differ from preprocessor variables?",
        "Describe your approach to optimizing a slow-loading web page.",
        "How do you handle cross-browser compatibility issues?",
        "Explain the event loop in JavaScript with a concrete example.",
        "What is the difference between `==` and `===` in JavaScript?",
        "Describe the CSS box model and how it affects layout.",
        "What are Web Workers and when would you use them?",
        "Explain lazy loading and its benefits for performance.",
        "How do you ensure web accessibility (a11y) in your projects?",
    ],
    "Backend Developer": [
        "Explain RESTful API design principles and best practices.",
        "How would you design a caching strategy for a high-traffic API?",
        "Describe the differences between SQL and NoSQL databases.",
        "How do you handle database migrations in a production environment?",
        "Explain the concept of microservices and their trade-offs.",
        "What is connection pooling and why is it important?",
        "Describe how JWT authentication works.",
        "How would you handle rate limiting in an API?",
        "Explain the ACID properties in databases.",
        "What are message queues and when should you use them?",
    ],
    "Data Scientist": [
        "Explain overfitting and how you would prevent it.",
        "How would you handle imbalanced datasets in a classification problem?",
        "Describe the bias-variance tradeoff with an example.",
        "What is regularization and when would you use L1 vs L2?",
        "Walk me through your feature engineering process.",
        "Explain the difference between supervised and unsupervised learning.",
        "How do you evaluate model performance beyond just accuracy?",
        "Describe cross-validation and its purpose.",
        "What is gradient boosting and how does it work?",
        "How do you handle missing data in a dataset?",
    ],
    "Full-Stack Developer": [
        "How do you manage state in a full-stack application?",
        "Explain your deployment and CI/CD pipeline experience.",
        "How would you design a real-time chat feature?",
        "Describe your approach to API versioning.",
        "How do you ensure security in web applications?",
        "Explain the difference between server-side and client-side rendering.",
        "What are WebSockets and how do they differ from HTTP?",
        "How would you architect a scalable full-stack app?",
        "Describe your experience with Docker and containerization.",
        "What is OAuth and how does it work?",
    ],
    "DevOps Engineer": [
        "Explain the benefits of containerization with Docker.",
        "How would you design a zero-downtime deployment strategy?",
        "Describe your experience with infrastructure as code (Terraform, Ansible).",
        "How do you monitor and alert on production systems?",
        "Explain GitOps principles and their benefits.",
        "What is Kubernetes and what problems does it solve?",
        "Describe the differences between blue-green and canary deployments.",
        "How do you manage secrets in a cloud environment?",
        "Explain the concept of service mesh (e.g., Istio).",
        "How would you troubleshoot high CPU usage on a production server?",
    ],
    "Mobile Developer": [
        "What are the key differences between native and cross-platform development?",
        "How do you optimize mobile app performance?",
        "Explain app lifecycle management on iOS or Android.",
        "How do you handle offline functionality in mobile apps?",
        "Describe your approach to mobile security best practices.",
        "What is the difference between React Native and Flutter?",
        "How do you handle push notifications across platforms?",
        "Explain memory management in iOS or Android.",
        "What are some strategies for reducing app bundle size?",
        "How do you conduct testing for mobile applications?",
    ],
}

BEHAVIORAL_BANK = [
    "Tell me about a time you led a team through a difficult technical decision.",
    "Describe a situation where you had to meet a tight deadline. How did you handle it?",
    "Give an example of when you received critical feedback and how you responded.",
    "Tell me about a project that failed and what you learned from it.",
    "Describe a time you had to learn a new technology quickly.",
    "Tell me about a conflict with a colleague and how you resolved it.",
    "Give an example of going above and beyond for a project.",
    "Describe how you prioritize tasks when everything seems urgent.",
    "Tell me about a time you improved a process at your company.",
    "Where do you see yourself in 5 years in this role?",
]

HR_BANK = [
    "Tell me about yourself and your professional journey.",
    "Why do you want to work for our company specifically?",
    "What are your greatest professional strengths?",
    "What is your biggest weakness and how are you working on it?",
    "What are your salary expectations?",
    "How do you handle working under pressure or in stressful situations?",
    "Describe your ideal work environment.",
    "Why are you leaving your current position?",
    "How do you stay up to date with industry trends?",
    "What motivates you most in your work?",
]

SYSTEM_DESIGN_BANK = [
    "How would you design a URL shortener like bit.ly?",
    "Design a scalable notification system for millions of users.",
    "How would you build a distributed cache system?",
    "Design a ride-sharing app backend (like Uber).",
    "How would you architect a video streaming platform?",
    "Design a social media feed system with real-time updates.",
    "How would you build a search autocomplete system?",
    "Design a rate-limiting system for an API.",
    "How would you design a distributed file storage system?",
    "Design a real-time collaborative document editor.",
]

def get_questions(role, level, interview_type, num, prev_scores):
    client = get_client()
    diff = "medium"
    if prev_scores:
        avg = sum(prev_scores) / len(prev_scores)
        diff = "hard" if avg >= 7.5 else ("easy" if avg < 4.5 else "medium")

    if client:
        diff_map = {"easy":"foundational, beginner-friendly", "medium":"intermediate", "hard":"advanced, challenging"}
        type_map = {
            "Technical":"technical/coding", "Behavioral":"behavioral (STAR format)",
            "System Design":"system design and architecture", "HR / General":"HR and general professional",
            "Mixed":"mixed technical, behavioral, and situational",
        }
        prompt = f"""You are a senior interviewer. Generate {num} {diff_map[diff]} {type_map.get(interview_type,'mixed')} interview questions for a {level} {role}.
Return ONLY a valid JSON array of strings. No markdown, no preamble.
Example: ["Q1?", "Q2?"]"""
        try:
            resp = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role":"user","content":prompt}],
                temperature=0.8, max_tokens=900
            )
            raw = resp.choices[0].message.content.strip().replace("```json","").replace("```","").strip()
            qs = json.loads(raw)
            return qs[:num], diff
        except Exception:
            pass

    # Fallback question bank
    if interview_type == "Behavioral":
        pool = BEHAVIORAL_BANK.copy()
    elif interview_type == "System Design":
        pool = SYSTEM_DESIGN_BANK.copy()
    elif interview_type == "HR / General":
        pool = HR_BANK.copy()
    elif interview_type == "Mixed":
        pool = (QUESTION_BANK.get(role,[]) + BEHAVIORAL_BANK + HR_BANK)
    else:
        pool = QUESTION_BANK.get(role, BEHAVIORAL_BANK).copy()

    random.shuffle(pool)
    return pool[:num], diff

def evaluate_answer(question, answer, role, level, interview_type):
    client = get_client()
    if client and len(answer.strip()) > 10:
        prompt = f"""You are an expert interviewer evaluating a {level} {role} candidate.
Interview Type: {interview_type}
Question: {question}
Candidate Answer: {answer}

Return ONLY valid JSON (no markdown):
{{"score":<int 0-10>,"strengths":"<1-2 sentences>","improvements":"<1-2 sentences>","ideal_answer":"<2-3 sentences>","verdict":"<Excellent|Good|Average|Poor>"}}"""
        try:
            resp = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role":"user","content":prompt}],
                temperature=0.3, max_tokens=500
            )
            raw = resp.choices[0].message.content.strip().replace("```json","").replace("```","").strip()
            return json.loads(raw)
        except Exception:
            pass

    # Mock feedback
    words = len(answer.split())
    score = min(10, max(1, words // 10 + random.randint(2, 5)))
    verdict = "Excellent" if score>=8 else ("Good" if score>=6 else ("Average" if score>=4 else "Poor"))
    return {
        "score": score, "verdict": verdict,
        "strengths": "You addressed the core concept and provided relevant context in your response.",
        "improvements": "Consider adding concrete examples or metrics to make your answer more compelling.",
        "ideal_answer": "A strong answer includes specific technical details, real-world examples, trade-off analysis, and measurable outcomes.",
    }

# ── NAVBAR HTML ───────────────────────────────────────────────────────────────
NAV = """<div class="navbar fade-in">
  <div class="nav-logo">
    <div class="nav-logo-icon">🧠</div>InterviewIQ
  </div>
</div>"""

# ── PAGE: HOME ────────────────────────────────────────────────────────────────
def page_home():
    st.markdown(NAV, unsafe_allow_html=True)
    st.markdown("""
    <div class="hero">
      <div class="hero-grid"></div>
      <div class="hero-content fade-in">
        <div class="badge">🤖 Powered by Generative AI</div>
        <h1 class="hero-title">Ace your next tech interview<br>with <span>AI coaching</span></h1>
        <p class="hero-sub">Practice with adaptive mock interviews that evaluate your answers in real time, adjust difficulty to your level, and give structured feedback to help you improve.</p>
        <div class="role-pills">
          <div class="role-pill">Frontend Developer</div>
          <div class="role-pill">Backend Developer</div>
          <div class="role-pill">Full-Stack Developer</div>
          <div class="role-pill">DevOps Engineer</div>
          <div class="role-pill">Data Scientist</div>
          <div class="role-pill">Mobile Developer</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns([2,3,2])
    with c2:
        if st.button("🚀  Start Practicing Free  →", key="hero_cta", use_container_width=True):
            st.session_state.page = "setup"; st.rerun()

    st.markdown("""
    <div class="section">
      <div class="divider"></div>
      <p class="section-label">Everything you need</p>
      <h2 class="section-title">Complete AI interview preparation toolkit</h2>
      <p class="section-sub">Six powerful features designed to help you land your dream role.</p>
      <div class="cards-grid fade-in-1">
        <div class="card"><div class="card-icon">🤖</div><div class="card-title">AI-Powered Questions</div><div class="card-text">Role-specific questions tailored to your target position and experience level, generated in real time.</div></div>
        <div class="card"><div class="card-icon">🎯</div><div class="card-title">Adaptive Difficulty</div><div class="card-text">Questions dynamically adjust based on your performance. Score well and the challenge increases automatically.</div></div>
        <div class="card"><div class="card-icon">💬</div><div class="card-title">Instant Evaluation</div><div class="card-text">Get scored 0–10 on technical accuracy, conceptual depth, and problem-solving approach after every answer.</div></div>
        <div class="card"><div class="card-icon">⚡</div><div class="card-title">Structured Feedback</div><div class="card-text">Receive detailed strengths, areas to improve, and a model answer after every response.</div></div>
        <div class="card"><div class="card-icon">📊</div><div class="card-title">Performance Analytics</div><div class="card-text">Track your scores across sessions with trends and category breakdowns on your dashboard.</div></div>
        <div class="card"><div class="card-icon">🏢</div><div class="card-title">All Interview Types</div><div class="card-text">Technical, Behavioral, System Design, HR/General, and Mixed — covering every real interview scenario.</div></div>
      </div>
    </div>
    <div class="section" style="padding-top:0;">
      <div style="text-align:center;">
        <p class="section-label">How it works</p>
        <h2 class="section-title">Three simple steps to interview mastery</h2>
      </div>
      <div class="steps-grid fade-in-2">
        <div class="step"><div class="step-num">01</div><div class="step-title">Configure</div><div class="step-text">Choose your target role, experience level, and interview type — Technical, Behavioral, HR, or Mixed.</div></div>
        <div class="step"><div class="step-num">02</div><div class="step-title">Practice</div><div class="step-text">Answer AI-generated questions with adaptive difficulty. Take your time and think clearly.</div></div>
        <div class="step"><div class="step-num">03</div><div class="step-title">Improve</div><div class="step-text">Review detailed feedback, track your progress, and retry weak areas until you're confident.</div></div>
      </div>
    </div>
    <div class="section" style="padding-top:0;">
      <div class="cta-banner fade-in-3">
        <h2 style="font-family:'Syne',sans-serif;font-size:2.2rem;font-weight:800;color:#fff;margin-bottom:0.75rem;position:relative;">Ready to ace your interview?</h2>
        <p style="font-size:1rem;color:var(--muted);margin-bottom:2rem;position:relative;">Join and start practicing with AI-powered mock interviews today.</p>
        <div style="display:flex;gap:2rem;justify-content:center;font-size:0.85rem;color:var(--muted);margin-top:1rem;position:relative;">
          <span>✅ No credit card</span><span>✅ Unlimited practice</span><span>✅ Instant AI feedback</span>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns([2,3,2])
    with c2:
        if st.button("✨  Get Started Free  →", key="cta_bot", use_container_width=True):
            st.session_state.page = "setup"; st.rerun()
    if len(st.session_state.sessions) > 0:
        c1, c2, c3 = st.columns([2,3,2])
        with c2:
            if st.button("📊  View Dashboard", key="dash_btn", use_container_width=True):
                st.session_state.page = "dashboard"; st.rerun()

    st.markdown("""
    <div style="text-align:center;padding:2rem;border-top:1px solid var(--border);margin-top:2rem;">
      <p style="font-size:0.78rem;color:var(--muted);">🧠 InterviewIQ · Built for HEC Generative AI Hackathon 2026 · Powered by OpenAI</p>
    </div>
    """, unsafe_allow_html=True)

# ── PAGE: SETUP ───────────────────────────────────────────────────────────────
def page_setup():
    st.markdown(NAV, unsafe_allow_html=True)
    _, mid, _ = st.columns([1,5,1])
    with mid:
        st.markdown("""
        <div style="padding:2.5rem 0 1rem;" class="fade-in">
          <h2 style="font-family:'Syne',sans-serif;font-size:2rem;font-weight:800;color:#fff;margin-bottom:0.4rem;">Configure Your Interview</h2>
          <p style="color:var(--muted);font-size:0.95rem;margin-bottom:2rem;">Choose your target role, experience level, and interview style.</p>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("🔑  OpenAI API Key (optional — enables real AI questions & evaluation)"):
            key = st.text_input("", type="password", value=st.session_state.api_key, placeholder="sk-...", label_visibility="collapsed")
            st.session_state.api_key = key
            st.caption("Without a key, a built-in question bank is used. Your key is never stored or logged.")

        st.markdown("---")
        st.markdown("**🎯 Target Role**")
        roles = list(QUESTION_BANK.keys())
        role = st.selectbox("", roles, index=roles.index(st.session_state.role) if st.session_state.role in roles else 0, label_visibility="collapsed")
        st.session_state.role = role

        st.markdown("**📊 Experience Level**")
        levels = ["Junior (0–2 years)", "Mid-Level (2–5 years)", "Senior (5–10 years)", "Lead / Staff (10+ years)"]
        level = st.radio("", levels, index=1, horizontal=True, label_visibility="collapsed")
        st.session_state.level = level

        st.markdown("**💼 Interview Type**")
        types = ["Technical", "Behavioral", "System Design", "HR / General", "Mixed"]
        itype = st.radio("", types, index=0, horizontal=True, label_visibility="collapsed")
        st.session_state.interview_type = itype

        st.markdown("**🔢 Number of Questions**")
        num = st.radio("", [3, 5, 8, 10], index=1, horizontal=True, label_visibility="collapsed")
        st.session_state.num_questions = num

        st.markdown(f"""
        <div class="session-summary">
          <div class="sum-item"><label>Role</label><span>{role}</span></div>
          <div class="sum-item"><label>Level</label><span>{level.split('(')[0].strip()}</span></div>
          <div class="sum-item"><label>Type</label><span>{itype}</span></div>
          <div class="sum-item"><label>Questions</label><span>{num}</span></div>
        </div>
        """, unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            if st.button("← Home", key="back_h"):
                st.session_state.page = "home"; st.rerun()
        with c2:
            if st.button("🚀  Start Interview →", key="start_i", use_container_width=True):
                with st.spinner("Generating personalized questions…"):
                    qs, diff = get_questions(role, level, itype, num, st.session_state.scores)
                st.session_state.questions = qs
                st.session_state.difficulties = [diff] * len(qs)
                st.session_state.current_q = 0
                st.session_state.answers = []
                st.session_state.feedbacks = []
                st.session_state.page = "interview"
                st.rerun()

# ── PAGE: INTERVIEW ───────────────────────────────────────────────────────────
def page_interview():
    st.markdown(NAV, unsafe_allow_html=True)
    qs = st.session_state.questions
    idx = st.session_state.current_q

    if idx >= len(qs):
        st.session_state.page = "results"; st.rerun(); return

    pct = int((idx / len(qs)) * 100)
    diff = (st.session_state.difficulties or ["medium"])[min(idx, len(st.session_state.difficulties)-1)]
    diff_cls = {"easy":"diff-easy","medium":"diff-medium","hard":"diff-hard"}.get(diff,"diff-medium")
    diff_icon = {"easy":"🟢","medium":"🟡","hard":"🔴"}.get(diff,"🟡")

    _, mid, _ = st.columns([1,5,1])
    with mid:
        st.markdown(f"""
        <div class="fade-in" style="padding:2rem 0 1rem;">
          <div class="progress-bar-wrap">
            <div class="progress-bar-fill" style="width:{pct}%"></div>
          </div>
          <p style="font-size:0.78rem;font-weight:600;letter-spacing:0.12em;text-transform:uppercase;color:var(--teal3);margin-bottom:0.75rem;">
            Question {idx+1} of {len(qs)} &nbsp;·&nbsp; {st.session_state.role} &nbsp;·&nbsp; {st.session_state.interview_type}
          </p>
          <div class="{diff_cls} diff-badge">{diff_icon} {diff.capitalize()} difficulty</div>
          <h2 style="font-family:'Syne',sans-serif;font-size:1.35rem;font-weight:700;color:#fff;line-height:1.45;margin-bottom:2rem;">{qs[idx]}</h2>
          <div class="tip-box">💡 <span>Take a moment to structure your answer. For technical questions, think aloud and explain your reasoning clearly.</span></div>
          <p style="font-size:0.8rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:var(--teal3);margin-bottom:0.5rem;">Your Answer</p>
        </div>
        """, unsafe_allow_html=True)

        answer = st.text_area("", key=f"ans_{idx}", placeholder="Type your answer here… Be specific, use examples, explain your reasoning.", label_visibility="collapsed", height=180)

        c1, c2, c3 = st.columns([1,2,1])
        with c2:
            if st.button("Submit Answer →", key=f"sub_{idx}", use_container_width=True):
                if len(answer.strip()) < 5:
                    st.warning("Please write at least a few words before submitting.")
                else:
                    with st.spinner("AI is evaluating your answer…"):
                        fb = evaluate_answer(qs[idx], answer, st.session_state.role, st.session_state.level, st.session_state.interview_type)
                    st.session_state.answers.append(answer)
                    st.session_state.feedbacks.append(fb)
                    st.session_state.scores.append(fb.get("score", 5))
                    st.session_state.current_q += 1
                    st.rerun()

# ── PAGE: RESULTS ─────────────────────────────────────────────────────────────
def page_results():
    st.markdown(NAV, unsafe_allow_html=True)
    fbs = st.session_state.feedbacks
    qs = st.session_state.questions
    ans = st.session_state.answers
    scores = [f.get("score",5) for f in fbs]
    avg = round(sum(scores)/len(scores),1) if scores else 0
    sc_cls = "score-high" if avg>=7.5 else ("score-mid" if avg>=4.5 else "score-low")

    # Save session
    st.session_state.sessions.append({
        "date": datetime.now().strftime("%b %d, %Y · %H:%M"),
        "role": st.session_state.role, "type": st.session_state.interview_type,
        "level": st.session_state.level, "avg_score": avg, "num_q": len(qs),
    })

    _, mid, _ = st.columns([1,5,1])
    with mid:
        st.markdown(f"""
        <div class="fade-in" style="padding:2rem 0;text-align:center;">
          <div class="{sc_cls} score-circle">{avg}<span style="font-size:0.7rem;opacity:0.7">/10</span></div>
          <h2 style="font-family:'Syne',sans-serif;font-size:1.9rem;font-weight:800;color:#fff;margin-bottom:0.4rem;">Interview Complete!</h2>
          <p style="color:var(--muted);">{st.session_state.role} · {st.session_state.interview_type} · {st.session_state.level.split('(')[0].strip()}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 📋 Detailed Breakdown")
        for i,(q,a,fb) in enumerate(zip(qs,ans,fbs)):
            sc = fb.get("score",5)
            sc_c = "score-high" if sc>=7.5 else ("score-mid" if sc>=4.5 else "score-low")
            with st.expander(f"Q{i+1}: {q[:65]}…   |   {sc}/10  {fb.get('verdict','')}"):
                cc1,cc2 = st.columns([1,4])
                with cc1:
                    st.markdown(f'<div class="score-circle {sc_c}" style="width:64px;height:64px;font-size:1.3rem;">{sc}</div>', unsafe_allow_html=True)
                with cc2:
                    st.markdown(f"**Q:** {q}")
                    st.markdown(f"**Your answer:** {a}")
                st.markdown(f"""
                <div class="feedback-card">
                  <div style="margin-bottom:1rem;"><div style="font-size:0.75rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#10b981;margin-bottom:0.3rem;">✅ Strengths</div><div style="font-size:0.9rem;color:var(--text);line-height:1.6;">{fb.get('strengths','—')}</div></div>
                  <div style="margin-bottom:1rem;"><div style="font-size:0.75rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#f59e0b;margin-bottom:0.3rem;">⚠️ Areas to Improve</div><div style="font-size:0.9rem;color:var(--text);line-height:1.6;">{fb.get('improvements','—')}</div></div>
                  <div><div style="font-size:0.75rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:var(--teal3);margin-bottom:0.3rem;">💡 Ideal Answer</div><div style="font-size:0.9rem;color:var(--text);line-height:1.6;">{fb.get('ideal_answer','—')}</div></div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
        c1,c2 = st.columns(2)
        with c1:
            if st.button("🔄  Practice Again", key="retry", use_container_width=True):
                for k in ["questions","answers","feedbacks","difficulties"]: st.session_state[k] = []
                st.session_state.current_q = 0
                st.session_state.page = "setup"; st.rerun()
        with c2:
            if st.button("📊  Dashboard", key="go_dash", use_container_width=True):
                st.session_state.page = "dashboard"; st.rerun()

# ── PAGE: DASHBOARD ───────────────────────────────────────────────────────────
def page_dashboard():
    st.markdown(NAV, unsafe_allow_html=True)
    sessions = st.session_state.sessions
    all_scores = st.session_state.scores
    avg = round(sum(all_scores)/len(all_scores),1) if all_scores else 0
    trend = "↑" if (len(all_scores)>1 and all_scores[-1]>all_scores[0]) else ("↓" if len(all_scores)>1 else "N/A")

    _, mid, _ = st.columns([1,5,1])
    with mid:
        st.markdown(f"""
        <div class="fade-in" style="padding:2rem 0 1rem;">
          <h2 style="font-family:'Syne',sans-serif;font-size:2rem;font-weight:800;color:#fff;margin-bottom:0.25rem;">Dashboard</h2>
          <p style="color:var(--muted);font-size:0.9rem;margin-bottom:2rem;">Track your progress and start new interviews</p>
        </div>
        <div class="dash-stats fade-in">
          <div class="stat-card"><div class="stat-icon">📚</div><div class="stat-value">{len(sessions)}</div><div class="stat-label">Interviews</div></div>
          <div class="stat-card"><div class="stat-icon">📝</div><div class="stat-value">{len(all_scores)}</div><div class="stat-label">Questions Answered</div></div>
          <div class="stat-card"><div class="stat-icon">🎯</div><div class="stat-value">{avg if avg else '—'}</div><div class="stat-label">Average Score</div></div>
          <div class="stat-card"><div class="stat-icon">📈</div><div class="stat-value">{trend}</div><div class="stat-label">Trend</div></div>
        </div>
        """, unsafe_allow_html=True)

        if all_scores:
            st.markdown("#### 📊 Score Trend")
            import pandas as pd
            df = pd.DataFrame({"Q#": range(1,len(all_scores)+1), "Score": all_scores})
            st.line_chart(df.set_index("Q#"), color="#00f5d4", height=220)

        st.markdown("#### 🕐 Recent Sessions")
        if sessions:
            for s in reversed(sessions[-8:]):
                sc = s["avg_score"]
                c = "#10b981" if sc>=7.5 else ("#f59e0b" if sc>=4.5 else "#ef4444")
                st.markdown(f"""
                <div class="session-card">
                  <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div><div style="font-weight:600;color:#fff;">{s['role']} · {s['type']}</div>
                    <div style="font-size:0.78rem;color:var(--muted);margin-top:2px;">{s['date']} · {s['level'].split('(')[0].strip()} · {s['num_q']} questions</div></div>
                    <div style="font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:800;color:{c};">{sc}/10</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No interviews yet. Start your first one!")

        c1,c2 = st.columns(2)
        with c1:
            if st.button("← Home", key="dh"): st.session_state.page="home"; st.rerun()
        with c2:
            if st.button("+ New Interview", key="dn", use_container_width=True):
                st.session_state.page="setup"; st.rerun()

# ── ROUTER ────────────────────────────────────────────────────────────────────
{
    "home": page_home,
    "setup": page_setup,
    "interview": page_interview,
    "results": page_results,
    "dashboard": page_dashboard,
}.get(st.session_state.page, page_home)()
