"""Idempotent seed command populating Colleges, Branches, Semesters, JNTUH R22 Subjects, Quizzes/Exams, and Sample Analytics."""
from datetime import timedelta
import random

from django.core.management.base import BaseCommand
from django.utils import timezone

from portal.models import (
    AttemptAnswer,
    Branch,
    College,
    Question,
    QuestionBankItem,
    QuizExam,
    Semester,
    StudentAttempt,
    Subject,
    SyllabusUnit,
)
from portal.services.gemini_service import build_question_ai_summary, generate_attempt_summary
from portal.views import compute_jntuh_grade
from .curriculum_data import (
    BRANCHES,
    COLLEGES,
    FLAGSHIP_CONTENT,
    SEMESTERS,
    SUBJECTS_BY_BRANCH_SEM,
    build_generic_units,
)


def make_generic_quiz_questions(subject_title, units):
    """Create clean, syllabus-grounded MCQs and 1 short answer for non-flagship subjects."""
    mcqs = []
    # Rotate distinct units as distractors so every question is accurate and self-consistent
    for idx in range(5):
        u_num, u_title, u_topics, _ = units[idx]
        target_topic = u_topics[0]
        other_titles = [units[j][1] for j in range(5) if j != idx][:3]
        options = [u_title] + other_titles
        correct_idx = idx % 4
        # Move correct answer into deterministic rotated position
        options[0], options[correct_idx] = options[correct_idx], options[0]
        mcqs.append((
            u_num,
            f"Under JNTUH R22 {subject_title}, the topic \"{target_topic}\" belongs primarily to which syllabus unit?",
            options,
            correct_idx,
            f"In the {subject_title} R22 syllabus, \"{target_topic}\" is covered in Unit {u_num}: {u_title}.",
        ))
    short = [
        (
            2,
            f"Briefly explain the core concepts studied in Unit 2 ({units[1][1]}) of {subject_title} and give one practical engineering application.",
            f"Unit 2 ({units[1][1]}) covers {', '.join(units[1][2][:3])}. These methods help engineers analyze system behavior, apply structured design rules, and optimize real-world performance.",
            ['unit', 'design', 'analysis', 'application', 'system'],
            5,
        )
    ]
    return mcqs, short


class Command(BaseCommand):
    help = 'Seeds Colleges, Branches, Semesters, JNTUH R22 Subjects, Quizzes, Exams, and Sample Dashboard Analytics'

    def handle(self, *args, **options):
        self.stdout.write('Seeding It\'s Exam Babe JNTUH R22 database...')

        # 1. Colleges
        college_objs = {}
        for c in COLLEGES:
            obj, _ = College.objects.update_or_create(code=c['code'], defaults=c)
            college_objs[c['code']] = obj

        # 2. Branches (linked to all colleges)
        branch_objs = {}
        for b in BRANCHES:
            obj, _ = Branch.objects.update_or_create(code=b['code'], defaults=b)
            obj.colleges.set(college_objs.values())
            branch_objs[b['code']] = obj

        # 3. Semesters (1..8 across 4 years)
        sem_objs = {}
        for s in SEMESTERS:
            obj, _ = Semester.objects.update_or_create(number=s['number'], defaults=s)
            sem_objs[s['number']] = obj

        # 4. Subjects, Syllabus Units, Question Banks, Active Quizzes & Subject-Wise Exams
        total_subjects = 0
        total_quizzes = 0
        for branch_code, sems in SUBJECTS_BY_BRANCH_SEM.items():
            branch = branch_objs[branch_code]
            for sem_num, subj_list in sems.items():
                sem = sem_objs[sem_num]
                for order_idx, (code, jntuh_code, title, category, credits, icon, icon_bg, icon_color) in enumerate(subj_list, start=1):
                    flagship = FLAGSHIP_CONTENT.get(title)
                    overview = (
                        flagship['overview']
                        if flagship
                        else f"Telangana JNTUH R22 curriculum course ({jntuh_code}) for {branch.code} {sem.label}. Covers 5 structured theory/applied units with active quizzes and AI-summarized exam prep."
                    )
                    subject, _ = Subject.objects.update_or_create(
                        branch=branch,
                        semester=sem,
                        code=code,
                        defaults={
                            'jntuh_code': jntuh_code,
                            'title': title,
                            'category': category,
                            'credits': credits,
                            'regulation': 'JNTUH R22',
                            'icon': icon,
                            'icon_bg': icon_bg,
                            'icon_color': icon_color,
                            'overview': overview,
                            'order': order_idx,
                        },
                    )
                    total_subjects += 1

                    # Syllabus Units
                    units_data = flagship['units'] if flagship else build_generic_units(title, branch_code)
                    for u_num, u_title, u_topics, u_summary in units_data:
                        SyllabusUnit.objects.update_or_create(
                            subject=subject,
                            unit_number=u_num,
                            defaults={'title': u_title, 'topics': u_topics, 'summary': u_summary},
                        )

                    # Only seed quizzes/bank if not already populated (idempotent & preserves student attempts!)
                    if not subject.question_bank.exists():
                        if flagship:
                            for u_num, q_txt, a_txt, ai_sum, marks, diff in flagship['question_bank']:
                                QuestionBankItem.objects.create(
                                    subject=subject,
                                    unit_number=u_num,
                                    question_text=q_txt,
                                    answer_text=a_txt,
                                    ai_summary=ai_sum,
                                    marks=marks,
                                    difficulty=diff,
                                    tags=['JNTUH R22', f'Unit {u_num}', f'{marks}M'],
                                    is_important=True,
                                )
                        else:
                            for u_num in (1, 3):
                                u_info = units_data[u_num - 1]
                                QuestionBankItem.objects.create(
                                    subject=subject,
                                    unit_number=u_num,
                                    question_text=f"Explain the key concepts of {u_info[1]} in {title} with neat examples.",
                                    answer_text=f"{u_info[3]} Core topics include: {', '.join(u_info[2])}. Start with clear definitions, illustrate the working principle with a labeled diagram, and conclude with two practical engineering applications.",
                                    ai_summary=f"**Core Idea:** Master {u_info[1]} under JNTUH R22.\n\n**Key Exam Points:**\n- " + "\n- ".join(u_info[2][:4]),
                                    marks=10,
                                    difficulty='Medium',
                                    tags=['JNTUH R22', f'Unit {u_num}', '10M'],
                                    is_important=True,
                                )

                    if not subject.quizzes_exams.exists():
                        if flagship:
                            mcqs = flagship['quiz_mcqs']
                            shorts = flagship['exam_short']

                            # Active Quick Quiz (MCQs)
                            quiz = QuizExam.objects.create(
                                subject=subject,
                                title=f'{title} — Active Revision Quiz',
                                exam_type='quiz',
                                description=f'Fast-paced JNTUH R22 MCQ quiz covering Units 1–5 of {title} with instant AI-summarized answer takeaways.',
                                unit_scope=None,
                                duration_minutes=12,
                                total_marks=len(mcqs),
                                pass_percentage=40,
                                difficulty='Medium',
                                is_active=True,
                            )
                            for i, (u_num, q_text, opts, corr_i, expl) in enumerate(mcqs, start=1):
                                Question.objects.create(
                                    quiz_exam=quiz,
                                    order=i,
                                    unit_number=u_num,
                                    question_type='mcq',
                                    text=q_text,
                                    options=opts,
                                    correct_option_index=corr_i,
                                    explanation=expl,
                                    marks=1.0,
                                )
                            total_quizzes += 1

                            # Subject-Wise Examination (Mixed MCQs + Descriptive AI-graded!)
                            exam_mcqs = mcqs[:6]
                            exam_total = sum(1.0 for _ in exam_mcqs) + sum(s[4] for s in shorts)
                            exam = QuizExam.objects.create(
                                subject=subject,
                                title=f'{title} — Subject-Wise Mid/End Exam',
                                exam_type='exam',
                                description=f'Full JNTUH R22 pattern simulation combining objective MCQs and descriptive 5-mark answers evaluated with AI summary feedback.',
                                unit_scope=None,
                                duration_minutes=25,
                                total_marks=exam_total,
                                pass_percentage=40,
                                difficulty='Hard',
                                is_active=True,
                            )
                            ord_num = 1
                            for u_num, q_text, opts, corr_i, expl in exam_mcqs:
                                Question.objects.create(
                                    quiz_exam=exam,
                                    order=ord_num,
                                    unit_number=u_num,
                                    question_type='mcq',
                                    text=q_text,
                                    options=opts,
                                    correct_option_index=corr_i,
                                    explanation=expl,
                                    marks=1.0,
                                )
                                ord_num += 1
                            for u_num, q_text, model_ans, kws, marks in shorts:
                                Question.objects.create(
                                    quiz_exam=exam,
                                    order=ord_num,
                                    unit_number=u_num,
                                    question_type='short',
                                    text=q_text,
                                    model_answer=model_ans,
                                    keywords=kws,
                                    explanation=model_ans,
                                    marks=float(marks),
                                )
                                ord_num += 1
                            total_quizzes += 1

                            # Unit 1–2 Focused Mini Test
                            unit_mcqs = [m for m in mcqs if m[0] in (1, 2)][:4]
                            if len(unit_mcqs) >= 2:
                                u_test = QuizExam.objects.create(
                                    subject=subject,
                                    title=f'{title} — Mid-I Unit Test (U1–U2)',
                                    exam_type='unit_test',
                                    description=f'Targeted Mid-I preparation test covering Unit 1 & Unit 2 of {title}.',
                                    unit_scope=1,
                                    duration_minutes=8,
                                    total_marks=len(unit_mcqs),
                                    pass_percentage=40,
                                    difficulty='Easy',
                                    is_active=True,
                                )
                                for i, (u_num, q_text, opts, corr_i, expl) in enumerate(unit_mcqs, start=1):
                                    Question.objects.create(
                                        quiz_exam=u_test,
                                        order=i,
                                        unit_number=u_num,
                                        question_type='mcq',
                                        text=q_text,
                                        options=opts,
                                        correct_option_index=corr_i,
                                        explanation=expl,
                                        marks=1.0,
                                    )
                                total_quizzes += 1
                        else:
                            mcqs, shorts = make_generic_quiz_questions(title, units_data)
                            quiz = QuizExam.objects.create(
                                subject=subject,
                                title=f'{title} — Active Syllabus Quiz',
                                exam_type='quiz',
                                description=f'Active R22 syllabus check covering all 5 units of {title}.',
                                unit_scope=None,
                                duration_minutes=10,
                                total_marks=len(mcqs),
                                pass_percentage=40,
                                difficulty='Easy',
                                is_active=True,
                            )
                            for i, (u_num, q_text, opts, corr_i, expl) in enumerate(mcqs, start=1):
                                Question.objects.create(
                                    quiz_exam=quiz,
                                    order=i,
                                    unit_number=u_num,
                                    question_type='mcq',
                                    text=q_text,
                                    options=opts,
                                    correct_option_index=corr_i,
                                    explanation=expl,
                                    marks=1.0,
                                )
                            total_quizzes += 1

                            exam = QuizExam.objects.create(
                                subject=subject,
                                title=f'{title} — Subject-Wise Practice Exam',
                                exam_type='exam',
                                description=f'Combined MCQ and descriptive practice exam for {title} ({jntuh_code}).',
                                unit_scope=None,
                                duration_minutes=20,
                                total_marks=4 + shorts[0][4],
                                pass_percentage=40,
                                difficulty='Medium',
                                is_active=True,
                            )
                            for i, (u_num, q_text, opts, corr_i, expl) in enumerate(mcqs[:4], start=1):
                                Question.objects.create(
                                    quiz_exam=exam,
                                    order=i,
                                    unit_number=u_num,
                                    question_type='mcq',
                                    text=q_text,
                                    options=opts,
                                    correct_option_index=corr_i,
                                    explanation=expl,
                                    marks=1.0,
                                )
                            u_num, q_text, model_ans, kws, marks = shorts[0]
                            Question.objects.create(
                                quiz_exam=exam,
                                order=5,
                                unit_number=u_num,
                                question_type='short',
                                text=q_text,
                                model_answer=model_ans,
                                keywords=kws,
                                explanation=model_ans,
                                marks=float(marks),
                            )
                            total_quizzes += 1

        # 5. Seed realistic sample attempts if none exist yet so the Analytics Dashboard shines right away!
        if not StudentAttempt.objects.exists():
            self._seed_sample_attempts(college_objs)

        self.stdout.write(
            self.style.SUCCESS(
                f'Done! Seeded {College.objects.count()} colleges, {Branch.objects.count()} branches, '
                f'{Semester.objects.count()} semesters, {total_subjects} subjects, '
                f'{QuizExam.objects.count()} active quizzes/exams, {Question.objects.count()} questions, '
                f'and {StudentAttempt.objects.count()} attempts.'
            )
        )

    def _seed_sample_attempts(self, college_objs):
        rng = random.Random(42)
        now = timezone.now()
        sample_profiles = [
            ('Aarav Reddy', '22WJ1A0501', 'GNITC', 'CSE', 'Computer Networks', 0.90, 18),
            ('Sneha Rao', '22WJ1A0514', 'GNITC', 'CSE', 'Design & Analysis of Algorithms', 0.80, 16),
            ('Karthik Goud', '22WJ1A0529', 'GNITC', 'CSE', 'DBMS', 0.88, 14),
            ('Ananya Sharma', '22WJ1A0542', 'GNITC', 'CSE', 'Operating Systems', 0.75, 12),
            ('Rohit Kumar', '22WJ1A0508', 'GNIT', 'CSE', 'Data Analytics', 0.62, 10),
            ('Divya Nair', '22WJ1A0519', 'GNIT', 'CSE', 'DevOps', 0.88, 8),
            ('Aarav Reddy', '22WJ1A0501', 'GNITC', 'CSE', 'DevOps', 0.75, 7),
            ('Pranav Verma', '22WJ1A0407', 'GNITC', 'ECE', 'Digital Signal Processing', 0.80, 6),
            ('Harika Devi', '22WJ1A0415', 'GNU', 'ECE', 'Control Systems', 0.60, 5),
            ('Teja Sai', '22WJ1A1204', 'GNU', 'IT', 'Computer Networks', 0.80, 4),
            ('Meghana P', '22WJ1A6603', 'GNITC', 'CSM', 'Machine Learning', 0.80, 3),
            ('Siddharth V', '22WJ1A0209', 'GNIT', 'EEE', 'Power Electronics', 0.60, 2),
            ('Aarav Reddy', '22WJ1A0501', 'GNITC', 'CSE', 'Data Analytics', 0.88, 2),
            ('Kavya M', '22WJ1A0533', 'CBIT', 'CSE', 'Design & Analysis of Algorithms', 0.90, 1),
            ('Nikhil K', '22WJ1A0561', 'JNTUH', 'CSE', 'Operating Systems', 0.50, 1),
        ]

        for name, roll, col_code, br_code, subj_title, target_acc, days_ago in sample_profiles:
            quiz = (
                QuizExam.objects.filter(
                    subject__branch__code=br_code,
                    subject__title=subj_title,
                    exam_type='quiz',
                )
                .prefetch_related('questions')
                .first()
            )
            if not quiz:
                continue

            questions = list(quiz.questions.all().order_by('order'))
            if not questions:
                continue

            correct_cnt = 0
            wrong_cnt = 0
            score = 0.0
            total_m = 0.0
            unit_stats = {}
            rows = []
            ai_rows = []

            for q in questions:
                total_m += q.marks
                uk = str(q.unit_number)
                unit_stats.setdefault(uk, {'correct': 0, 'total': 0, 'score': 0.0, 'max_score': 0.0})
                unit_stats[uk]['total'] += 1
                unit_stats[uk]['max_score'] += q.marks

                pick_right = rng.random() < target_acc
                if pick_right:
                    sel = q.correct_option_index
                    is_corr = True
                    m_aw = q.marks
                    correct_cnt += 1
                    unit_stats[uk]['correct'] += 1
                else:
                    wrong_choices = [i for i in range(len(q.options)) if i != q.correct_option_index]
                    sel = wrong_choices[0] if wrong_choices else 0
                    is_corr = False
                    m_aw = 0.0
                    wrong_cnt += 1

                score += m_aw
                unit_stats[uk]['score'] += m_aw
                q_sum = build_question_ai_summary(q, sel, '', is_corr, m_aw)
                rows.append((q, sel, is_corr, m_aw, q_sum))
                corr_txt = q.options[q.correct_option_index] if q.options and q.correct_option_index is not None else q.model_answer
                ai_rows.append({'unit_number': q.unit_number, 'question_text': q.text, 'correct_answer': corr_txt, 'explanation': q.explanation, 'is_correct': is_corr})

            pct = round((score / total_m) * 100, 1) if total_m else 0
            grade, passed = compute_jntuh_grade(pct, quiz.pass_percentage)
            for uk, st in unit_stats.items():
                st['accuracy'] = round((st['score'] / st['max_score']) * 100, 1) if st['max_score'] else 0

            attempt = StudentAttempt.objects.create(
                quiz_exam=quiz,
                college=college_objs.get(col_code),
                branch=quiz.subject.branch,
                student_name=name,
                roll_number=roll,
                time_taken_seconds=rng.randint(180, 620),
                score_obtained=round(score, 2),
                total_marks=round(total_m, 2),
                percentage=pct,
                correct_count=correct_cnt,
                wrong_count=wrong_cnt,
                unanswered_count=0,
                grade=grade,
                passed=passed,
                unit_breakdown=unit_stats,
                is_sample=True,
            )
            # Backdate submitted_at for realistic trend chart
            StudentAttempt.objects.filter(pk=attempt.pk).update(submitted_at=now - timedelta(days=days_ago))
            attempt.refresh_from_db()

            AttemptAnswer.objects.bulk_create([
                AttemptAnswer(
                    attempt=attempt,
                    question=q,
                    selected_option_index=sel,
                    written_answer='',
                    is_correct=is_c,
                    marks_awarded=ma,
                    ai_question_summary=qs,
                )
                for (q, sel, is_c, ma, qs) in rows
            ])
            attempt.ai_summary = generate_attempt_summary(attempt, ai_rows)
            attempt.save(update_fields=['ai_summary'])
