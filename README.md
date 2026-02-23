# 🧠 InterviewIQ — AI Mock Interview Platform

> Built for the HEC Generative AI Hackathon 2026

Practice with adaptive AI-powered mock interviews, get real-time feedback, and track your progress.

## ✨ Features
- AI-Powered Questions for 6 tech roles
- Adaptive Difficulty (adjusts based on your scores)
- 5 Interview Types: Technical, Behavioral, System Design, HR/General, Mixed
- Instant AI Evaluation with score 0-10 + feedback
- Dashboard with score trends

## 🚀 Run Locally

```bash
git clone https://github.com/YOUR_USERNAME/interviewiq.git
cd interviewiq
pip install -r requirements.txt
streamlit run app.py
```

## 🐙 Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit - InterviewIQ"
git remote add origin https://github.com/YOUR_USERNAME/interviewiq.git
git branch -M main
git push -u origin main
```

## 🤗 Deploy to Hugging Face Spaces

### Step 1 - Create Space
1. Go to https://huggingface.co/spaces
2. Click "Create new Space"
3. Name: `interviewiq` | SDK: **Streamlit** | Visibility: Public
4. Click Create Space

### Step 2 - Upload Files
**Option A (Web UI):**
- Files tab → Add file → Upload files
- Upload `app.py` and `requirements.txt`
- Commit → auto-deploys!

**Option B (Git):**
```bash
git clone https://huggingface.co/spaces/YOUR_HF_USERNAME/interviewiq
cd interviewiq
cp /path/to/app.py .
cp /path/to/requirements.txt .
git add . && git commit -m "Deploy" && git push
```

### Step 3 - Add API Key (Optional)
Space Settings → Repository secrets → Add `OPENAI_API_KEY`

### Your app goes live at:
`https://huggingface.co/spaces/YOUR_HF_USERNAME/interviewiq`

## 🛠️ Tech Stack
- Streamlit · OpenAI GPT-3.5 · Python 3.9+
