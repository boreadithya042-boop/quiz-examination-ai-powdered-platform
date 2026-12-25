# It's Exam Babe — AI-Powered Online Quiz & Examination Portal (JNTUH R22)

A full-stack online quiz, subject-wise examination, and student performance analytics portal inspired by **It's Exam Babe**, built for **Telangana JNTUH R22** engineering students with **React.js**, **HTML/CSS**, **Python Django**, **Django REST Framework**, **SQLite**, and **Google Gemini API**.

---

## Features

1. **College Selection (`HomeView`)** — Matches the warm cream *Your Exam Survival Kit* landing page (`No Login Required`) with **GNITC**, **GNIT**, **GNU**, **JNTUH**, and **CBIT**.
2. **Engineering Branches (`DepartmentView`)** — Includes **CSE**, **ECE**, **EEE**, **IT**, **CSM (AI & ML)**, **CSD (Data Science)**, **ME**, and **CE**.
3. **4 Years / 8 Semesters (`SemesterView`)** — Organized identically as `1ST YEAR` (Sem 1–2), `2ND YEAR` (Sem 3–4), `3RD YEAR` (Sem 5–6), and `4TH YEAR` (Sem 7–8) with color-coded notebook icons and live subject/quiz counts.
4. **JNTUH R22 Subjects & Syllabus (`SubjectView` & `SubjectDetailView`)** — **206 seeded subjects** across all 8 branches & 8 semesters, including the exact 6 GNITC Semester 5 CSE subjects (`22PC0CS14` Computer Networks, `22PC0CS13` DAA, `22PE0CS03` Data Analytics, `22PC0CS15` DevOps, `22PC0CS17` DBMS, `22PC0CS16` Operating Systems), each with a **5-unit syllabus**, **question bank with AI cheat-card summaries**, **active quizzes**, and **subject-wise examinations**.
5. **Active Quizzes & Subject-Wise Exams (`QuizExamRunner`)** — Live countdown timer, question palette, mark-for-review, MCQ + descriptive short-answer support, and exam integrity (answers hidden until submission).
6. **Post-Submission AI Summary (`ResultSummaryView`)** — JNTUH R22 grading (`O`, `A+`, `A`, `B+`, `B`, `C`, `F`), unit-wise mastery breakdown, holistic AI performance summary (strengths, weak units, personalized study plan, key concepts), and **per-question AI-summarized answers**.
7. **Student Performance Analytics Dashboard (`DashboardView`)** — Interactive **Recharts** visualizations (score trend area chart, subject-wise mastery bar chart, accuracy donut, unit mastery bars, college readiness comparison, recent history table) filterable by college, branch, semester, and roll number, plus **AI Coach Insights**.
8. **Floating Gemini AI Study Tutor (`AiChatbotDrawer`)** — Context-aware chatbot mapped to the active college, branch, semester, and subject with persistent chat history in the database.

---

## Tech Stack

- **Frontend:** HTML5, CSS3, React.js 18 (Vite), Lucide Icons, Recharts
- **Backend:** Python 3, Django 5.2, Django REST Framework, `django-cors-headers`
- **Database:** SQLite (`backend/db.sqlite3`) — easily swappable to PostgreSQL via `DATABASES` in `settings.py`
- **AI Engine:** Google Gemini API (`google-genai` SDK, `gemini-2.5-flash`) with an intelligent built-in fallback tutor/summarizer when `GEMINI_API_KEY` is not yet configured

---

## Quick Start (Windows)

### Option 1: One-click launcher
```powershell
.\start_portal.ps1
```

### Option 2: Run backend & frontend separately

**1. Backend (Django REST Framework)**
```powershell
cd backend
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_data   # Already pre-seeded!
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

**2. Enable Live Google Gemini AI (Recommended)**
Copy `backend\.env.example` to `backend\.env` and add your Gemini API key:
```env
GEMINI_API_KEY=your_real_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```
Restart Django — the badge automatically flips from *Smart Tutor Mode* to **Gemini AI Live**.

**3. Frontend (React + Vite)**
```powershell
cd frontend
npm run dev
```
Open `http://localhost:5173`.

**Optional Django Admin:**
```powershell
cd backend
.\.venv\Scripts\python.exe manage.py createsuperuser
```
Visit `http://127.0.0.1:8000/admin/` to add or edit colleges, branches, subjects, quizzes, and questions.

---

## REST API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/health/` | Service health, DB counts & Gemini status |
| `GET` | `/api/colleges/` | List colleges |
| `GET` | `/api/colleges/<code>/branches/` | Branches for a college |
| `GET` | `/api/semesters/?branch=<code>` | All 8 semesters with counts |
| `GET` | `/api/subjects/?branch=&semester=&search=&category=` | Subjects filtered by branch/sem |
| `GET` | `/api/subjects/<id>/` | Full subject syllabus, active quizzes, exams, QB & stats |
| `GET` | `/api/quizzes/<id>/` | Quiz/exam questions (answers withheld) |
| `POST` | `/api/quizzes/<id>/submit/` | Grade submission & generate AI summaries |
| `GET` | `/api/attempts/<id>/` | Past attempt detail & AI report |
| `POST` | `/api/attempts/<id>/regenerate-ai/` | Refresh AI summary |
| `POST` | `/api/questions/<id>/ai-summary/` | AI cheat-card summary for a QB item |
| `GET` | `/api/dashboard/` | Aggregated analytics metrics |
| `POST` | `/api/dashboard/ai-insights/` | AI Coach insights on performance |
| `GET/POST` | `/api/ai/chat/` | Context-aware Gemini AI study chatbot |

---

> **"with love GNITC ❤️ CSE Student"**
