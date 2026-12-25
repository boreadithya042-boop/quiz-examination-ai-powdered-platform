from collections import defaultdict
from django.conf import settings
from django.db.models import Avg, Count, Max, Q
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import (
    AttemptAnswer,
    Branch,
    ChatMessage,
    College,
    Question,
    QuestionBankItem,
    QuizExam,
    Semester,
    StudentAttempt,
    Subject,
    SyllabusUnit,
)
from .serializers import (
    BranchSerializer,
    ChatMessageSerializer,
    CollegeSerializer,
    QuestionBankItemSerializer,
    QuizExamDetailSerializer,
    QuizExamListSerializer,
    SemesterSerializer,
    StudentAttemptDetailSerializer,
    StudentAttemptListSerializer,
    SubjectListSerializer,
    SyllabusUnitSerializer,
)
from .services.gemini_service import (
    build_question_ai_summary,
    generate_attempt_summary,
    generate_chat_reply,
    generate_dashboard_insights,
    is_gemini_configured,
    summarize_question_bank_item,
)


def compute_jntuh_grade(percentage: float, pass_percentage: float = 40.0):
    """Map percentage to JNTUH R22 letter grade."""
    if percentage < pass_percentage:
        return 'F', False
    if percentage >= 90:
        return 'O', True
    if percentage >= 80:
        return 'A+', True
    if percentage >= 70:
        return 'A', True
    if percentage >= 60:
        return 'B+', True
    if percentage >= 50:
        return 'B', True
    return 'C', True


@api_view(['GET'])
def health_check(request):
    return Response({
        'status': 'ok',
        'app': "It's Exam Babe — AI Quiz & Examination Portal",
        'regulation': 'JNTUH R22',
        'gemini_configured': is_gemini_configured(),
        'gemini_model': settings.GEMINI_MODEL or 'gemini-2.5-flash',
        'counts': {
            'colleges': College.objects.count(),
            'branches': Branch.objects.count(),
            'semesters': Semester.objects.count(),
            'subjects': Subject.objects.count(),
            'quizzes_exams': QuizExam.objects.filter(is_active=True).count(),
            'questions': Question.objects.count(),
            'attempts': StudentAttempt.objects.count(),
        },
    })


@api_view(['GET'])
def list_colleges(request):
    colleges = College.objects.annotate(branch_count=Count('branches', distinct=True)).order_by('order', 'code')
    return Response(CollegeSerializer(colleges, many=True).data)


@api_view(['GET'])
def list_branches(request, college_ref):
    college = College.objects.filter(code__iexact=college_ref).first()
    if college is None and str(college_ref).isdigit():
        college = College.objects.filter(pk=int(college_ref)).first()
    if college is None:
        return Response({'detail': 'College not found.'}, status=status.HTTP_404_NOT_FOUND)

    branches = (
        college.branches.all()
        .annotate(
            subject_count=Count('subjects', distinct=True),
            quiz_count=Count(
                'subjects__quizzes_exams',
                filter=Q(subjects__quizzes_exams__is_active=True),
                distinct=True,
            ),
        )
        .order_by('order', 'code')
    )
    return Response({
        'college': CollegeSerializer(college).data,
        'branches': BranchSerializer(branches, many=True).data,
    })


@api_view(['GET'])
def list_semesters(request):
    branch_code = request.query_params.get('branch', '').strip()
    branch = Branch.objects.filter(code__iexact=branch_code).first() if branch_code else None

    semesters = Semester.objects.all().order_by('number')
    data = []
    for sem in semesters:
        qs = Subject.objects.filter(semester=sem)
        if branch:
            qs = qs.filter(branch=branch)
        subject_count = qs.count()
        active_quiz_count = QuizExam.objects.filter(subject__in=qs, is_active=True).count()
        item = SemesterSerializer(sem).data
        item['subject_count'] = subject_count
        item['active_quiz_count'] = active_quiz_count
        data.append(item)

    return Response(data)


@api_view(['GET'])
def list_subjects(request):
    branch_code = request.query_params.get('branch', '').strip()
    semester_num = request.query_params.get('semester', '').strip()
    search = request.query_params.get('search', '').strip()
    category = request.query_params.get('category', '').strip()

    qs = Subject.objects.select_related('branch', 'semester')
    if branch_code:
        qs = qs.filter(branch__code__iexact=branch_code)
    if semester_num.isdigit():
        qs = qs.filter(semester__number=int(semester_num))
    if category and category.lower() != 'all':
        qs = qs.filter(category__iexact=category)
    if search:
        qs = qs.filter(
            Q(title__icontains=search)
            | Q(code__icontains=search)
            | Q(jntuh_code__icontains=search)
        )

    qs = qs.annotate(
        question_count=Count('quizzes_exams__questions', distinct=True),
        bank_count=Count('question_bank', distinct=True),
        active_quiz_count=Count(
            'quizzes_exams',
            filter=Q(quizzes_exams__is_active=True, quizzes_exams__exam_type__in=['quiz', 'unit_test']),
            distinct=True,
        ),
        active_exam_count=Count(
            'quizzes_exams',
            filter=Q(quizzes_exams__is_active=True, quizzes_exams__exam_type='exam'),
            distinct=True,
        ),
        syllabus_count=Count('syllabus_units', distinct=True),
    ).order_by('semester__number', 'order', 'code')

    return Response(SubjectListSerializer(qs, many=True).data)


@api_view(['GET'])
def subject_detail(request, pk):
    subject = get_object_or_404(Subject.objects.select_related('branch', 'semester'), pk=pk)
    roll_number = request.query_params.get('roll_number', '').strip()

    units = SyllabusUnitSerializer(subject.syllabus_units.all(), many=True).data
    bank = QuestionBankItemSerializer(subject.question_bank.all(), many=True).data

    quizzes_qs = subject.quizzes_exams.filter(is_active=True).annotate(
        question_count=Count('questions', distinct=True),
        attempt_count=Count('attempts', distinct=True),
        best_percentage=Max('attempts__percentage'),
    )
    quizzes = QuizExamListSerializer(quizzes_qs, many=True).data

    attempts_qs = StudentAttempt.objects.filter(quiz_exam__subject=subject)
    if roll_number:
        attempts_qs = attempts_qs.filter(roll_number__iexact=roll_number)

    agg = attempts_qs.aggregate(
        total=Count('id'),
        avg_score=Avg('percentage'),
        best=Max('percentage'),
        passed=Count('id', filter=Q(passed=True)),
    )
    total_att = agg['total'] or 0

    # Aggregate unit mastery from attempts
    unit_totals = defaultdict(lambda: {'correct': 0, 'total': 0})
    for att in attempts_qs.only('unit_breakdown'):
        for u_key, u_val in (att.unit_breakdown or {}).items():
            unit_totals[str(u_key)]['correct'] += u_val.get('correct', 0)
            unit_totals[str(u_key)]['total'] += u_val.get('total', 0)

    unit_mastery = []
    for u_num in range(1, 6):
        st = unit_totals.get(str(u_num), {'correct': 0, 'total': 0})
        acc = round((st['correct'] / st['total']) * 100, 1) if st['total'] > 0 else 0
        unit_mastery.append({
            'unit': f'Unit {u_num}',
            'unit_number': u_num,
            'correct': st['correct'],
            'total': st['total'],
            'accuracy': acc,
        })

    recent_attempts = StudentAttemptListSerializer(attempts_qs[:6], many=True).data

    return Response({
        'subject': {
            'id': subject.id,
            'code': subject.code,
            'jntuh_code': subject.jntuh_code,
            'title': subject.title,
            'branch_code': subject.branch.code,
            'branch_name': subject.branch.name,
            'semester_number': subject.semester.number,
            'semester_label': subject.semester.label,
            'year_label': subject.semester.year_label,
            'category': subject.category,
            'credits': float(subject.credits),
            'regulation': subject.regulation,
            'icon': subject.icon,
            'icon_bg': subject.icon_bg,
            'icon_color': subject.icon_color,
            'overview': subject.overview,
        },
        'syllabus_units': units,
        'quizzes_exams': quizzes,
        'question_bank': bank,
        'stats': {
            'total_attempts': total_att,
            'average_score': round(agg['avg_score'] or 0, 1),
            'best_score': round(agg['best'] or 0, 1),
            'pass_rate': round(((agg['passed'] or 0) / total_att) * 100, 1) if total_att else 0,
            'unit_mastery': unit_mastery,
            'recent_attempts': recent_attempts,
        },
    })


@api_view(['GET'])
def quiz_exam_detail(request, pk):
    quiz = get_object_or_404(
        QuizExam.objects.select_related('subject', 'subject__branch', 'subject__semester')
        .prefetch_related('questions'),
        pk=pk,
        is_active=True,
    )
    return Response(QuizExamDetailSerializer(quiz).data)


@api_view(['POST'])
def submit_quiz_exam(request, pk):
    quiz = get_object_or_404(
        QuizExam.objects.select_related('subject', 'subject__branch', 'subject__semester')
        .prefetch_related('questions'),
        pk=pk,
    )
    payload = request.data or {}
    raw_answers = payload.get('answers') or []
    student_name = (payload.get('student_name') or 'Guest Student').strip()[:120] or 'Guest Student'
    roll_number = (payload.get('roll_number') or '').strip().upper()[:40]
    college_code = (payload.get('college_code') or 'GNITC').strip()
    time_taken = max(0, int(payload.get('time_taken_seconds') or 0))

    college = College.objects.filter(code__iexact=college_code).first()
    branch = quiz.subject.branch

    # Index incoming answers by question_id
    answer_map = {}
    for item in raw_answers:
        qid = item.get('question_id')
        if qid is not None:
            answer_map[int(qid)] = item

    questions = list(quiz.questions.all().order_by('order', 'id'))
    score_obtained = 0.0
    total_marks = 0.0
    correct_count = 0
    wrong_count = 0
    unanswered_count = 0
    unit_stats = defaultdict(lambda: {'correct': 0, 'total': 0, 'score': 0.0, 'max_score': 0.0})

    evaluated_rows = []
    ai_payload_rows = []

    for q in questions:
        total_marks += q.marks
        u_key = str(q.unit_number)
        unit_stats[u_key]['total'] += 1
        unit_stats[u_key]['max_score'] += q.marks

        incoming = answer_map.get(q.id, {})
        sel_idx = incoming.get('selected_option_index')
        if sel_idx is not None and sel_idx != '':
            try:
                sel_idx = int(sel_idx)
            except (TypeError, ValueError):
                sel_idx = None
        else:
            sel_idx = None

        written = (incoming.get('written_answer') or '').strip()
        is_correct = False
        marks_awarded = 0.0

        if q.question_type == 'mcq':
            if sel_idx is None:
                unanswered_count += 1
            elif sel_idx == q.correct_option_index:
                is_correct = True
                marks_awarded = q.marks
                correct_count += 1
            else:
                wrong_count += 1
            correct_answer_text = (
                q.options[q.correct_option_index]
                if q.correct_option_index is not None and 0 <= q.correct_option_index < len(q.options)
                else q.model_answer
            )
        else:
            # Keyword-assisted rubric grading for short/descriptive answers
            correct_answer_text = q.model_answer or q.explanation
            if not written:
                unanswered_count += 1
            else:
                kws = [k.lower() for k in (q.keywords or []) if k]
                if kws:
                    hits = sum(1 for k in kws if k in written.lower())
                    ratio = hits / max(len(kws), 1)
                    if ratio >= 0.5 or len(written.split()) >= 18 and ratio >= 0.3:
                        is_correct = True
                        marks_awarded = round(q.marks * min(1.0, max(0.7, ratio + 0.25)), 1)
                        correct_count += 1
                    elif hits > 0 or len(written.split()) >= 8:
                        marks_awarded = round(q.marks * max(0.3, ratio), 1)
                        wrong_count += 1
                    else:
                        wrong_count += 1
                else:
                    words = len(written.split())
                    if words >= 12:
                        is_correct = True
                        marks_awarded = round(q.marks * 0.85, 1)
                        correct_count += 1
                    else:
                        marks_awarded = round(q.marks * 0.4, 1)
                        wrong_count += 1

        score_obtained += marks_awarded
        unit_stats[u_key]['score'] += marks_awarded
        if is_correct:
            unit_stats[u_key]['correct'] += 1

        q_summary = build_question_ai_summary(q, sel_idx, written, is_correct, marks_awarded)
        evaluated_rows.append((q, sel_idx, written, is_correct, marks_awarded, q_summary))
        ai_payload_rows.append({
            'unit_number': q.unit_number,
            'question_text': q.text,
            'correct_answer': correct_answer_text,
            'explanation': q.explanation,
            'is_correct': is_correct,
        })

    total_marks = total_marks or quiz.total_marks or 1.0
    score_obtained = round(score_obtained, 2)
    percentage = round((score_obtained / total_marks) * 100, 1)
    grade, passed = compute_jntuh_grade(percentage, quiz.pass_percentage)

    unit_breakdown = {}
    for u_key, st in sorted(unit_stats.items(), key=lambda x: int(x[0])):
        unit_breakdown[u_key] = {
            'correct': st['correct'],
            'total': st['total'],
            'score': round(st['score'], 2),
            'max_score': round(st['max_score'], 2),
            'accuracy': round((st['score'] / st['max_score']) * 100, 1) if st['max_score'] else 0,
        }

    attempt = StudentAttempt.objects.create(
        quiz_exam=quiz,
        college=college,
        branch=branch,
        student_name=student_name,
        roll_number=roll_number,
        time_taken_seconds=time_taken,
        score_obtained=score_obtained,
        total_marks=round(total_marks, 2),
        percentage=percentage,
        correct_count=correct_count,
        wrong_count=wrong_count,
        unanswered_count=unanswered_count,
        grade=grade,
        passed=passed,
        unit_breakdown=unit_breakdown,
        is_sample=False,
    )

    AttemptAnswer.objects.bulk_create([
        AttemptAnswer(
            attempt=attempt,
            question=q,
            selected_option_index=sel_idx,
            written_answer=written,
            is_correct=is_corr,
            marks_awarded=m_aw,
            ai_question_summary=q_sum,
        )
        for (q, sel_idx, written, is_corr, m_aw, q_sum) in evaluated_rows
    ])

    attempt.ai_summary = generate_attempt_summary(attempt, ai_payload_rows)
    attempt.save(update_fields=['ai_summary'])

    return Response(StudentAttemptDetailSerializer(attempt).data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def list_attempts(request):
    qs = StudentAttempt.objects.select_related(
        'quiz_exam', 'quiz_exam__subject', 'quiz_exam__subject__branch',
        'quiz_exam__subject__semester', 'college',
    )
    roll = request.query_params.get('roll_number', '').strip()
    college = request.query_params.get('college', '').strip()
    branch = request.query_params.get('branch', '').strip()
    subject_id = request.query_params.get('subject', '').strip()

    if roll:
        qs = qs.filter(roll_number__iexact=roll)
    if college:
        qs = qs.filter(college__code__iexact=college)
    if branch:
        qs = qs.filter(quiz_exam__subject__branch__code__iexact=branch)
    if subject_id.isdigit():
        qs = qs.filter(quiz_exam__subject_id=int(subject_id))

    return Response(StudentAttemptListSerializer(qs[:50], many=True).data)


@api_view(['GET'])
def attempt_detail(request, pk):
    attempt = get_object_or_404(
        StudentAttempt.objects.select_related(
            'quiz_exam', 'quiz_exam__subject', 'quiz_exam__subject__branch',
            'quiz_exam__subject__semester', 'college',
        ).prefetch_related('answers__question'),
        pk=pk,
    )
    return Response(StudentAttemptDetailSerializer(attempt).data)


@api_view(['POST'])
def regenerate_attempt_ai(request, pk):
    attempt = get_object_or_404(
        StudentAttempt.objects.select_related(
            'quiz_exam', 'quiz_exam__subject', 'quiz_exam__subject__branch',
            'quiz_exam__subject__semester',
        ).prefetch_related('answers__question'),
        pk=pk,
    )
    ai_payload_rows = []
    for ans in attempt.answers.all():
        q = ans.question
        correct_txt = (
            q.options[q.correct_option_index]
            if q.question_type == 'mcq' and q.correct_option_index is not None and 0 <= q.correct_option_index < len(q.options)
            else q.model_answer
        )
        ai_payload_rows.append({
            'unit_number': q.unit_number,
            'question_text': q.text,
            'correct_answer': correct_txt,
            'explanation': q.explanation,
            'is_correct': ans.is_correct,
        })
    attempt.ai_summary = generate_attempt_summary(attempt, ai_payload_rows)
    attempt.save(update_fields=['ai_summary'])
    return Response(StudentAttemptDetailSerializer(attempt).data)


@api_view(['POST'])
def question_bank_ai_summary(request, pk):
    item = get_object_or_404(QuestionBankItem.objects.select_related('subject'), pk=pk)
    result = summarize_question_bank_item(item)
    return Response(result)


@api_view(['GET'])
def dashboard_analytics(request):
    college_code = request.query_params.get('college', '').strip()
    branch_code = request.query_params.get('branch', '').strip()
    semester_num = request.query_params.get('semester', '').strip()
    roll_number = request.query_params.get('roll_number', '').strip()
    include_samples = request.query_params.get('include_samples', 'true').lower() != 'false'

    qs = StudentAttempt.objects.select_related(
        'quiz_exam', 'quiz_exam__subject', 'quiz_exam__subject__branch',
        'quiz_exam__subject__semester', 'college',
    )
    if college_code:
        qs = qs.filter(college__code__iexact=college_code)
    if branch_code:
        qs = qs.filter(quiz_exam__subject__branch__code__iexact=branch_code)
    if semester_num.isdigit():
        qs = qs.filter(quiz_exam__subject__semester__number=int(semester_num))
    if roll_number:
        qs = qs.filter(roll_number__iexact=roll_number)
    if not include_samples:
        qs = qs.filter(is_sample=False)

    attempts = list(qs.order_by('submitted_at'))
    total_attempts = len(attempts)

    if total_attempts == 0:
        return Response({
            'kpis': {
                'total_attempts': 0,
                'average_score': 0,
                'highest_score': 0,
                'pass_rate': 0,
                'total_questions_solved': 0,
                'total_time_minutes': 0,
                'best_subject': None,
                'weakest_subject': None,
            },
            'trend': [],
            'subject_performance': [],
            'unit_mastery': [{'unit': f'Unit {i}', 'unit_number': i, 'accuracy': 0, 'attempted': 0} for i in range(1, 6)],
            'accuracy_breakdown': [
                {'name': 'Correct', 'value': 0, 'color': '#16A34A'},
                {'name': 'Incorrect', 'value': 0, 'color': '#DC2626'},
                {'name': 'Unanswered', 'value': 0, 'color': '#94A3B8'},
            ],
            'grade_distribution': [],
            'branch_comparison': [],
            'college_comparison': [],
            'recent_attempts': [],
            'gemini_configured': is_gemini_configured(),
        })

    avg_score = round(sum(a.percentage for a in attempts) / total_attempts, 1)
    highest_score = round(max(a.percentage for a in attempts), 1)
    passed_count = sum(1 for a in attempts if a.passed)
    pass_rate = round((passed_count / total_attempts) * 100, 1)
    total_correct = sum(a.correct_count for a in attempts)
    total_wrong = sum(a.wrong_count for a in attempts)
    total_unanswered = sum(a.unanswered_count for a in attempts)
    total_time_min = round(sum(a.time_taken_seconds for a in attempts) / 60, 1)

    # Trend series (up to latest 16 attempts chronologically)
    trend = [
        {
            'label': a.submitted_at.strftime('%b %d'),
            'subject': a.quiz_exam.subject.code,
            'title': a.quiz_exam.title,
            'percentage': a.percentage,
            'grade': a.grade,
            'student': a.student_name,
        }
        for a in attempts[-16:]
    ]

    # Subject-wise aggregation
    subj_map = defaultdict(lambda: {'scores': [], 'title': '', 'code': '', 'branch': '', 'passed': 0})
    unit_map = defaultdict(lambda: {'score': 0.0, 'max_score': 0.0, 'correct': 0, 'total': 0})
    grade_map = defaultdict(int)
    branch_map = defaultdict(list)
    college_map = defaultdict(list)

    for a in attempts:
        s = a.quiz_exam.subject
        subj_map[s.id]['scores'].append(a.percentage)
        subj_map[s.id]['title'] = s.title
        subj_map[s.id]['code'] = s.code
        subj_map[s.id]['branch'] = s.branch.code
        if a.passed:
            subj_map[s.id]['passed'] += 1

        grade_map[a.grade] += 1
        branch_map[s.branch.code].append(a.percentage)
        college_map[a.college.code if a.college else 'GNITC'].append(a.percentage)

        for u_key, st in (a.unit_breakdown or {}).items():
            unit_map[str(u_key)]['score'] += st.get('score', 0)
            unit_map[str(u_key)]['max_score'] += st.get('max_score', 0)
            unit_map[str(u_key)]['correct'] += st.get('correct', 0)
            unit_map[str(u_key)]['total'] += st.get('total', 0)

    subject_performance = sorted(
        [
            {
                'subject_id': sid,
                'code': d['code'],
                'title': d['title'],
                'short_title': d['title'] if len(d['title']) <= 18 else d['title'][:16] + '…',
                'branch': d['branch'],
                'attempts': len(d['scores']),
                'average': round(sum(d['scores']) / len(d['scores']), 1),
                'best': round(max(d['scores']), 1),
                'pass_rate': round((d['passed'] / len(d['scores'])) * 100, 1),
            }
            for sid, d in subj_map.items()
        ],
        key=lambda x: x['average'],
        reverse=True,
    )

    best_subject = subject_performance[0]['title'] if subject_performance else None
    weakest_subject = subject_performance[-1]['title'] if subject_performance else None

    unit_mastery = []
    for i in range(1, 6):
        st = unit_map.get(str(i), {'score': 0, 'max_score': 0, 'correct': 0, 'total': 0})
        acc = round((st['score'] / st['max_score']) * 100, 1) if st['max_score'] else 0
        unit_mastery.append({
            'unit': f'Unit {i}',
            'unit_number': i,
            'accuracy': acc,
            'attempted': st['total'],
            'correct': st['correct'],
        })

    grade_order = ['O', 'A+', 'A', 'B+', 'B', 'C', 'F']
    grade_distribution = [
        {'grade': g, 'count': grade_map[g]}
        for g in grade_order
        if grade_map.get(g, 0) > 0
    ]

    branch_comparison = sorted(
        [
            {
                'branch': b,
                'average': round(sum(vals) / len(vals), 1),
                'attempts': len(vals),
            }
            for b, vals in branch_map.items()
        ],
        key=lambda x: x['average'],
        reverse=True,
    )

    college_comparison = sorted(
        [
            {
                'college': c,
                'average': round(sum(vals) / len(vals), 1),
                'attempts': len(vals),
            }
            for c, vals in college_map.items()
        ],
        key=lambda x: x['average'],
        reverse=True,
    )

    recent_attempts = StudentAttemptListSerializer(list(reversed(attempts[-12:])), many=True).data

    return Response({
        'kpis': {
            'total_attempts': total_attempts,
            'average_score': avg_score,
            'highest_score': highest_score,
            'pass_rate': pass_rate,
            'total_questions_solved': total_correct + total_wrong,
            'total_time_minutes': total_time_min,
            'best_subject': best_subject,
            'weakest_subject': weakest_subject,
        },
        'trend': trend,
        'subject_performance': subject_performance[:10],
        'unit_mastery': unit_mastery,
        'accuracy_breakdown': [
            {'name': 'Correct', 'value': total_correct, 'color': '#16A34A'},
            {'name': 'Incorrect', 'value': total_wrong, 'color': '#DC2626'},
            {'name': 'Unanswered', 'value': total_unanswered, 'color': '#CBD5E1'},
        ],
        'grade_distribution': grade_distribution,
        'branch_comparison': branch_comparison,
        'college_comparison': college_comparison,
        'recent_attempts': recent_attempts,
        'gemini_configured': is_gemini_configured(),
    })


@api_view(['POST'])
def dashboard_ai_insights(request):
    metrics = request.data or {}
    return Response(generate_dashboard_insights(metrics))


@api_view(['GET', 'POST'])
def ai_chat(request):
    if request.method == 'GET':
        session_id = request.query_params.get('session_id', 'default').strip() or 'default'
        msgs = ChatMessage.objects.filter(session_id=session_id).order_by('created_at', 'id')[:50]
        return Response({
            'session_id': session_id,
            'gemini_configured': is_gemini_configured(),
            'messages': ChatMessageSerializer(msgs, many=True).data,
        })

    payload = request.data or {}
    session_id = (payload.get('session_id') or 'default').strip()[:120] or 'default'
    message = (payload.get('message') or '').strip()
    context = payload.get('context') or {}

    if not message:
        return Response({'detail': 'Message cannot be empty.'}, status=status.HTTP_400_BAD_REQUEST)

    user_msg = ChatMessage.objects.create(
        session_id=session_id,
        role='user',
        content=message,
        context=context,
        provider='user',
    )

    history = [
        {'role': m.role, 'content': m.content}
        for m in ChatMessage.objects.filter(session_id=session_id).order_by('-created_at')[:8]
    ]
    history.reverse()

    ai_result = generate_chat_reply(message, context, history[:-1])

    bot_msg = ChatMessage.objects.create(
        session_id=session_id,
        role='assistant',
        content=ai_result['reply'],
        context=context,
        provider=ai_result['provider'],
    )

    return Response({
        'user_message': ChatMessageSerializer(user_msg).data,
        'assistant_message': ChatMessageSerializer(bot_msg).data,
        'gemini_configured': is_gemini_configured(),
        'provider': ai_result['provider'],
    })
