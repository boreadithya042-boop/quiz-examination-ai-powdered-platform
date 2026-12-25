"""Google Gemini AI integration with structured smart fallback for offline/no-key mode."""
import json
import logging
import re
from typing import Any, Dict, List, Optional

from django.conf import settings

logger = logging.getLogger(__name__)


def is_gemini_configured() -> bool:
    key = getattr(settings, 'GEMINI_API_KEY', '') or ''
    return bool(key and key != 'your_gemini_api_key_here' and len(key) > 10)


def _call_gemini(prompt: str, system_instruction: str = '') -> Optional[str]:
    if not is_gemini_configured():
        return None
    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        config = types.GenerateContentConfig(
            system_instruction=system_instruction or (
                "You are Exam Babe AI, a concise, encouraging Telangana JNTUH R22 "
                "engineering exam tutor helping B.Tech students revise smartly."
            ),
            temperature=0.45,
        )
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL or 'gemini-2.5-flash',
            contents=prompt,
            config=config,
        )
        text = getattr(response, 'text', None)
        return text.strip() if text else None
    except Exception as exc:
        logger.warning("Gemini API call failed, falling back to local summarizer: %s", exc)
        return None


def _extract_json(text: str) -> Optional[Dict[str, Any]]:
    if not text:
        return None
    cleaned = text.strip()
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned)
    if fence_match:
        cleaned = fence_match.group(1).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        brace_match = re.search(r"\{[\s\S]*\}", cleaned)
        if brace_match:
            try:
                return json.loads(brace_match.group(0))
            except json.JSONDecodeError:
                return None
    return None


def _truncate_sentence(text: str, max_len: int = 220) -> str:
    text = (text or '').strip()
    if len(text) <= max_len:
        return text
    cut = text[:max_len].rsplit(' ', 1)[0]
    return cut.rstrip('.,;:') + '...'


def build_question_ai_summary(question, selected_index, written_answer, is_correct, marks_awarded) -> Dict[str, str]:
    """Generate a concise exam-ready AI summary for a single quiz/exam question."""
    if question.question_type == 'mcq' and question.options:
        correct_ans = (
            question.options[question.correct_option_index]
            if question.correct_option_index is not None and 0 <= question.correct_option_index < len(question.options)
            else ''
        )
        base_expl = question.explanation or question.model_answer or f"The correct option is '{correct_ans}'."
        if selected_index is None:
            feedback = f"Not attempted. Lock in '{correct_ans}' for Unit {question.unit_number}."
        elif is_correct:
            feedback = f"Spot on! You correctly picked '{correct_ans}'."
        else:
            picked = (
                question.options[selected_index]
                if 0 <= selected_index < len(question.options)
                else 'invalid option'
            )
            feedback = f"You selected '{picked}', whereas the right answer is '{correct_ans}'."
        return {
            'summary': _truncate_sentence(base_expl, 260),
            'key_takeaway': f"Remember: {correct_ans}",
            'exam_tip': f"Unit {question.unit_number} frequently tests this concept in JNTUH R22 Part-A/MCQ and 5-mark definitions.",
            'feedback': feedback,
        }

    # Short / descriptive question
    model_ans = question.model_answer or question.explanation or 'Review the textbook definition and diagrams.'
    keywords = question.keywords or []
    matched = [kw for kw in keywords if kw.lower() in (written_answer or '').lower()]
    missing = [kw for kw in keywords if kw not in matched]
    if not (written_answer or '').strip():
        feedback = "No written answer submitted. Use the bulleted key points below to frame a 5/10-mark answer."
    elif is_correct:
        feedback = f"Strong response ({marks_awarded:g}/{question.marks:g}M). Covered key terms: {', '.join(matched[:5]) or 'core concept'}."
    else:
        miss_txt = f" Try including: {', '.join(missing[:4])}." if missing else ""
        feedback = f"Partial credit ({marks_awarded:g}/{question.marks:g}M).{miss_txt}"

    return {
        'summary': _truncate_sentence(model_ans, 280),
        'key_takeaway': (
            f"Essential keywords: {', '.join(keywords[:5])}"
            if keywords
            else f"Focus on clear definition, diagram/steps, and application (Unit {question.unit_number})."
        ),
        'exam_tip': "For JNTUH R22 descriptive exams, lead with a crisp definition, add a labeled diagram or flow, and end with 2 real-world examples.",
        'feedback': feedback,
    }


def generate_attempt_summary(attempt, answers_payload: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Generate comprehensive post-submission AI summary (Gemini live or smart fallback)."""
    subject = attempt.quiz_exam.subject
    quiz = attempt.quiz_exam
    unit_breakdown = attempt.unit_breakdown or {}

    strong_units = []
    weak_units = []
    for unit_key, stats in sorted(unit_breakdown.items(), key=lambda x: int(x[0])):
        acc = stats.get('accuracy', 0)
        entry = f"Unit {unit_key} ({acc:.0f}% accuracy)"
        if acc >= 70:
            strong_units.append(entry)
        else:
            weak_units.append(entry)

    # Try Gemini API first
    if is_gemini_configured():
        missed_samples = [
            f"- U{a['unit_number']}: {a['question_text'][:120]} | Correct: {a['correct_answer'][:120]}"
            for a in answers_payload
            if not a['is_correct']
        ][:8]
        prompt = f"""Analyze this JNTUH R22 engineering student's submission and return STRICT JSON only (no markdown outside JSON).
Subject: {subject.code} - {subject.title} ({subject.branch.code}, Semester {subject.semester.number})
Assessment: {quiz.title} ({quiz.get_exam_type_display()})
Score: {attempt.score_obtained:g}/{attempt.total_marks:g} ({attempt.percentage:.1f}%), Grade: {attempt.grade}, Passed: {attempt.passed}
Counts: {attempt.correct_count} correct, {attempt.wrong_count} wrong, {attempt.unanswered_count} unanswered
Unit Breakdown: {json.dumps(unit_breakdown)}
Missed / Weak Questions:
{chr(10).join(missed_samples) if missed_samples else 'None - perfect score!'}

Return a JSON object with exact keys:
{{
  "executive_summary": "2-3 encouraging, crisp sentences summarizing performance and exam readiness.",
  "strong_units": ["list of concise strings"],
  "weak_units": ["list of concise strings"],
  "study_plan": ["4 concrete, actionable revision steps tailored to the weak units and JNTUH R22 exams"],
  "key_concepts": ["5 crisp exam-ready takeaways/formulas/concepts to memorize from this assessment"],
  "motivational_note": "1 short warm motivational line for the student"
}}"""
        raw = _call_gemini(prompt)
        parsed = _extract_json(raw) if raw else None
        if parsed and parsed.get('executive_summary'):
            parsed.setdefault('strong_units', strong_units)
            parsed.setdefault('weak_units', weak_units)
            parsed.setdefault('study_plan', [])
            parsed.setdefault('key_concepts', [])
            parsed.setdefault('motivational_note', 'Keep revising smartly — you have got this!')
            parsed['generated_by'] = 'gemini'
            parsed['model'] = settings.GEMINI_MODEL or 'gemini-2.5-flash'
            return parsed

    # Smart deterministic fallback (works cleanly without API key)
    pct = attempt.percentage
    if pct >= 90:
        verdict = (
            f"Outstanding performance in {subject.title}! You scored {attempt.score_obtained:g}/{attempt.total_marks:g} "
            f"({pct:.1f}%, Grade {attempt.grade}), demonstrating strong command of JNTUH R22 core concepts."
        )
        motive = "Top-tier prep — maintain this pace and help a classmate revise!"
    elif pct >= 70:
        verdict = (
            f"Solid result in {subject.title} with {attempt.score_obtained:g}/{attempt.total_marks:g} "
            f"({pct:.1f}%, Grade {attempt.grade}). Clearing the highlighted weak topics will push you into O/A+ territory."
        )
        motive = "You are well above passing pace — one focused revision pass will lock in distinction!"
    elif pct >= 40:
        verdict = (
            f"You passed {quiz.title} with {attempt.score_obtained:g}/{attempt.total_marks:g} "
            f"({pct:.1f}%, Grade {attempt.grade}), though {attempt.wrong_count + attempt.unanswered_count} question(s) need tightening before university finals."
        )
        motive = "Good foundation built — target your weakest unit first for the biggest score jump."
    else:
        verdict = (
            f"Warm-up complete on {subject.title}: {attempt.score_obtained:g}/{attempt.total_marks:g} "
            f"({pct:.1f}%, Grade {attempt.grade}). Don't stress — reviewing the summarized model answers below will quickly clarify the gaps."
        )
        motive = "Every exam champ starts with a practice run. Re-attempt after reviewing the takeaways below!"

    # Extract concise key concepts from missed questions first, then others
    prioritized = sorted(answers_payload, key=lambda x: (1 if x['is_correct'] else 0, x['unit_number']))
    key_concepts = []
    for item in prioritized[:5]:
        ans_short = _truncate_sentence(item.get('correct_answer') or item.get('explanation') or '', 120)
        key_concepts.append(f"U{item['unit_number']}: {ans_short}")

    study_plan = []
    if weak_units:
        study_plan.append(f"Revisit {', '.join(weak_units[:2])} notes in the JNTUH R22 Syllabus tab and list 5-mark definitions.")
    if attempt.unanswered_count > 0:
        study_plan.append(f"Practice pacing to avoid leaving {attempt.unanswered_count} unanswered item(s) — attempt MCQs first, then descriptive answers.")
    study_plan.append(f"Review the AI-summarized answers for all {max(attempt.wrong_count, 1)} missed concept(s) and rewrite key terms in your own words.")
    study_plan.append(f"Ask the Gemini AI Tutor for a 5-point last-minute cheat sheet on {subject.title} ({subject.code}).")
    if pct >= 85:
        study_plan.append("Attempt the full Subject-Wise Examination under timed mode to simulate JNTUH R22 semester end-exams.")

    return {
        'executive_summary': verdict,
        'strong_units': strong_units if strong_units else ['Keep practicing to unlock your strongest unit!'],
        'weak_units': weak_units if weak_units else ['No weak units detected — consistent mastery across attempted units!'],
        'study_plan': study_plan[:4],
        'key_concepts': key_concepts or [f"Review Units 1-5 core definitions for {subject.title}."],
        'motivational_note': motive,
        'generated_by': 'smart_fallback',
        'model': 'Built-in Summarizer (set GEMINI_API_KEY for live Gemini)',
    }


def summarize_question_bank_item(item) -> Dict[str, str]:
    """Generate a concise AI answer summary for a QuestionBankItem."""
    if is_gemini_configured():
        prompt = f"""Summarize this JNTUH R22 exam question & answer into an ultra-crisp revision cheat card for {item.subject.code} {item.subject.title} (Unit {item.unit_number}, {item.marks} Marks).
Question: {item.question_text}
Answer: {item.answer_text}

Return plain concise markdown with:
- **Core Idea** (1 line)
- **Key Exam Points** (3-5 short bullets)
- **Memory Hook / Diagram Tip** (1 line)"""
        raw = _call_gemini(prompt)
        if raw:
            return {'summary': raw, 'provider': 'gemini'}

    summary_points = [
        f"- {s.strip().rstrip('.')}."
        for s in re.split(r'(?<=[.!?])\s+', item.answer_text.strip())
        if s.strip()
    ][:4]
    summary = item.ai_summary or (
        f"**Core Idea:** {_truncate_sentence(item.answer_text, 160)}\n\n"
        f"**Key Exam Points:**\n"
        + "\n".join(summary_points)
        + f"\n\n**Exam Tip ({item.marks}M):** Present definition → labeled flow/diagram → 2 practical examples for full JNTUH R22 marks."
    )
    if isinstance(item.ai_summary, str) and item.ai_summary.strip():
        summary = item.ai_summary.strip()
    return {'summary': summary, 'provider': 'smart_fallback'}


def generate_dashboard_insights(metrics: Dict[str, Any]) -> Dict[str, Any]:
    """Generate AI study coach insights from dashboard performance metrics."""
    if is_gemini_configured():
        prompt = f"""You are a student performance analytics coach for Telangana JNTUH R22 engineering students.
Analyze these metrics and provide crisp, encouraging advice as STRICT JSON:
{json.dumps(metrics, default=str)}

Return JSON with keys:
{{
  "headline": "Short punchy status headline",
  "summary": "2-3 sentence performance overview",
  "strengths": ["2-3 specific strengths"],
  "focus_areas": ["2-3 actionable areas to improve"],
  "next_action": "One concrete next quiz/exam step"
}}"""
        raw = _call_gemini(prompt)
        parsed = _extract_json(raw) if raw else None
        if parsed and parsed.get('summary'):
            parsed['provider'] = 'gemini'
            return parsed

    avg = metrics.get('average_score', 0)
    total = metrics.get('total_attempts', 0)
    best = metrics.get('best_subject') or 'your core subjects'
    weak = metrics.get('weakest_subject') or 'pending units'
    pass_rate = metrics.get('pass_rate', 0)

    if total == 0:
        return {
            'headline': 'Ready for your first score!',
            'summary': 'Take any active quiz or subject-wise exam to unlock live AI performance analytics and unit mastery tracking.',
            'strengths': ['No Login Required — jump straight into prep', 'Full JNTUH R22 syllabus across 8 semesters'],
            'focus_areas': ['Start with a 10-minute unit quiz in your current semester', 'Track consistency by entering your roll number'],
            'next_action': 'Select your college → branch → semester and launch an active quiz.',
            'provider': 'smart_fallback',
        }

    return {
        'headline': 'Strong Exam Momentum!' if avg >= 70 else 'Steady Progress — Level Up Next!',
        'summary': (
            f"Across {total} recorded attempt(s), average performance sits at {avg:.1f}% "
            f"with a {pass_rate:.0f}% pass rate. Highest mastery is in {best}."
        ),
        'strengths': [
            f"Leading subject: {best}",
            f"Overall pass consistency: {pass_rate:.0f}% across assessed exams",
            "Balanced exposure to both timed MCQs and descriptive JNTUH R22 answers",
        ],
        'focus_areas': [
            f"Boost revision time on {weak} to lift overall CGPA readiness",
            "Review post-submission AI answer summaries for missed questions right after each test",
            "Practice Unit III–V questions which carry high weightage in end-semester papers",
        ],
        'next_action': f"Retake an active quiz or subject exam in {weak} and compare your trend line.",
        'provider': 'smart_fallback',
    }


def generate_chat_reply(message: str, context: Dict[str, Any], history: List[Dict[str, str]]) -> Dict[str, str]:
    """Answer student doubts via Gemini API with subject/syllabus context + fallback."""
    ctx_parts = []
    for k in ('college', 'branch', 'semester', 'subject_code', 'subject_title', 'unit'):
        if context.get(k):
            ctx_parts.append(f"{k.replace('_', ' ').title()}: {context[k]}")
    ctx_str = " | ".join(ctx_parts) if ctx_parts else "General Telangana JNTUH R22 B.Tech"

    if is_gemini_configured():
        hist_text = "\n".join(
            f"{m['role'].capitalize()}: {m['content'][:400]}" for m in history[-6:]
        )
        prompt = f"""Context: {ctx_str}
Recent conversation:
{hist_text}

Student Question: {message}

Respond helpfully using clean markdown (short paragraphs, bullet points, bold key terms). Keep it exam-focused, clear, and student-friendly for JNTUH R22 preparation."""
        raw = _call_gemini(prompt)
        if raw:
            return {'reply': raw, 'provider': 'gemini'}

    # Helpful contextual fallback using DB syllabus if available
    subject_title = context.get('subject_title') or 'your selected subject'
    subject_code = context.get('subject_code') or ''
    lower_msg = message.lower()

    syllabus_hint = ''
    if subject_code:
        try:
            from portal.models import Subject
            subj = Subject.objects.filter(code=subject_code).first()
            if subj:
                units = list(subj.syllabus_units.all()[:5])
                if 'unit' in lower_msg:
                    num_match = re.search(r'unit\s*([1-5])', lower_msg)
                    if num_match:
                        u_num = int(num_match.group(1))
                        u_obj = next((u for u in units if u.unit_number == u_num), None)
                        if u_obj:
                            topics = "\n".join(f"- {t}" for t in (u_obj.topics or [])[:6])
                            return {
                                'reply': (
                                    f"### {subj.code} — {subj.title} (Unit {u_obj.unit_number}: {u_obj.title})\n\n"
                                    f"{u_obj.summary or 'Key JNTUH R22 unit topics:'}\n\n"
                                    f"**Important Topics to Revise:**\n{topics}\n\n"
                                    f"**Exam Strategy:** Prepare 1 crisp definition + 1 diagram/algorithm + 1 comparison table from this unit.\n\n"
                                    f"_Tip: Add `GEMINI_API_KEY` in `backend/.env` to unlock live Gemini deep explanations & custom Q&A!_"
                                ),
                                'provider': 'fallback',
                            }
                if units:
                    unit_list = "\n".join(f"- **Unit {u.unit_number}:** {u.title}" for u in units)
                    syllabus_hint = f"\n\n**JNTUH R22 Unit Map for {subj.title}:**\n{unit_list}"
                qb_items = list(subj.question_bank.all()[:3])
                if ('question' in lower_msg or 'important' in lower_msg or '10' in lower_msg or '5 mark' in lower_msg) and qb_items:
                    q_list = "\n".join(f"{i+1}. **[U{q.unit_number} · {q.marks}M]** {q.question_text}" for i, q in enumerate(qb_items))
                    return {
                        'reply': (
                            f"### High-Yield Exam Questions — {subj.title} ({subj.code})\n\n{q_list}\n\n"
                            f"Open the **Question Bank & Smart Answers** tab for full answers and one-click AI summaries!\n\n"
                            f"_Add `GEMINI_API_KEY` in `backend/.env` for live custom Gemini answers._"
                        ),
                        'provider': 'fallback',
                    }
        except Exception:
            pass

    if any(w in lower_msg for w in ('cheat', 'summary', 'revise', 'last minute', 'last-minute', 'tips')):
        return {
            'reply': (
                f"### Last-Minute Revision Blueprint — {subject_title}\n\n"
                f"1. **Focus on High-Weightage Units:** Start with Unit I (definitions & fundamentals) and Unit III–IV (core algorithms/architectures).\n"
                f"2. **Draw Diagrams:** JNTUH R22 evaluators award strong partial marks for neat labeled block diagrams, flows, and comparison tables.\n"
                f"3. **Write Structured Answers:** Definition → Core Mechanism → Example → Advantages/Applications.\n"
                f"4. **Test Yourself:** Take the active quiz inside {subject_title} to immediately get AI-summarized answer takeaways."
                f"{syllabus_hint}\n\n"
                f"_Offline Tutor Mode active — configure `GEMINI_API_KEY` in `backend/.env` for live Google Gemini responses._"
            ),
            'provider': 'fallback',
        }

    return {
        'reply': (
            f"Got your question on **{subject_title}**: *\"{message[:140]}\"*\n\n"
            f"Here is a quick exam-focused way to tackle this under **JNTUH R22**:\n"
            f"- Break the concept into **definition, working principle/steps, diagram, and real-world use case**.\n"
            f"- Try asking me *\"Summarize Unit 1\"*, *\"Top important questions\"*, or *\"Last-minute revision cheat sheet\"* for syllabus-mapped guidance."
            f"{syllabus_hint}\n\n"
            f"_Note: Running in built-in smart fallback mode. Add your `GEMINI_API_KEY` in `backend/.env` and restart Django to activate live Google Gemini AI._"
        ),
        'provider': 'fallback',
    }
