from rest_framework import serializers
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


class CollegeSerializer(serializers.ModelSerializer):
    branch_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = College
        fields = [
            'id', 'code', 'name', 'location', 'affiliation',
            'regulation', 'description', 'icon', 'accent_color',
            'order', 'branch_count',
        ]


class BranchSerializer(serializers.ModelSerializer):
    subject_count = serializers.IntegerField(read_only=True, default=0)
    quiz_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Branch
        fields = [
            'id', 'code', 'name', 'short_desc', 'icon',
            'accent_bg', 'accent_color', 'order',
            'subject_count', 'quiz_count',
        ]


class SemesterSerializer(serializers.ModelSerializer):
    subject_count = serializers.IntegerField(read_only=True, default=0)
    active_quiz_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Semester
        fields = [
            'id', 'number', 'year', 'year_label', 'label',
            'book_color', 'subject_count', 'active_quiz_count',
        ]


class SyllabusUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = SyllabusUnit
        fields = ['id', 'unit_number', 'title', 'topics', 'summary']


class QuestionBankItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestionBankItem
        fields = [
            'id', 'unit_number', 'question_text', 'answer_text',
            'ai_summary', 'marks', 'difficulty', 'tags', 'is_important',
        ]


class QuizExamListSerializer(serializers.ModelSerializer):
    question_count = serializers.IntegerField(read_only=True, default=0)
    attempt_count = serializers.IntegerField(read_only=True, default=0)
    best_percentage = serializers.FloatField(read_only=True, default=None)
    subject_title = serializers.CharField(source='subject.title', read_only=True)
    subject_code = serializers.CharField(source='subject.code', read_only=True)

    class Meta:
        model = QuizExam
        fields = [
            'id', 'title', 'exam_type', 'description', 'unit_scope',
            'duration_minutes', 'total_marks', 'pass_percentage',
            'difficulty', 'is_active', 'question_count', 'attempt_count',
            'best_percentage', 'subject_title', 'subject_code',
        ]


class PublicQuestionSerializer(serializers.ModelSerializer):
    """Question payload for active exam runner — hides correct answers."""

    class Meta:
        model = Question
        fields = ['id', 'order', 'unit_number', 'question_type', 'text', 'options', 'marks']


class QuizExamDetailSerializer(serializers.ModelSerializer):
    questions = PublicQuestionSerializer(many=True, read_only=True)
    subject_title = serializers.CharField(source='subject.title', read_only=True)
    subject_code = serializers.CharField(source='subject.code', read_only=True)
    branch_code = serializers.CharField(source='subject.branch.code', read_only=True)
    semester_number = serializers.IntegerField(source='subject.semester.number', read_only=True)

    class Meta:
        model = QuizExam
        fields = [
            'id', 'title', 'exam_type', 'description', 'unit_scope',
            'duration_minutes', 'total_marks', 'pass_percentage',
            'difficulty', 'is_active', 'subject_title', 'subject_code',
            'branch_code', 'semester_number', 'questions',
        ]


class SubjectListSerializer(serializers.ModelSerializer):
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    semester_number = serializers.IntegerField(source='semester.number', read_only=True)
    question_count = serializers.IntegerField(read_only=True, default=0)
    bank_count = serializers.IntegerField(read_only=True, default=0)
    active_quiz_count = serializers.IntegerField(read_only=True, default=0)
    active_exam_count = serializers.IntegerField(read_only=True, default=0)
    syllabus_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Subject
        fields = [
            'id', 'code', 'jntuh_code', 'title', 'branch_code',
            'semester_number', 'category', 'credits', 'regulation',
            'icon', 'icon_bg', 'icon_color', 'overview',
            'question_count', 'bank_count', 'active_quiz_count',
            'active_exam_count', 'syllabus_count',
        ]


class AttemptAnswerDetailSerializer(serializers.ModelSerializer):
    question_order = serializers.IntegerField(source='question.order', read_only=True)
    unit_number = serializers.IntegerField(source='question.unit_number', read_only=True)
    question_type = serializers.CharField(source='question.question_type', read_only=True)
    question_text = serializers.CharField(source='question.text', read_only=True)
    options = serializers.JSONField(source='question.options', read_only=True)
    correct_option_index = serializers.IntegerField(source='question.correct_option_index', read_only=True)
    model_answer = serializers.CharField(source='question.model_answer', read_only=True)
    explanation = serializers.CharField(source='question.explanation', read_only=True)
    max_marks = serializers.FloatField(source='question.marks', read_only=True)

    class Meta:
        model = AttemptAnswer
        fields = [
            'id', 'question_id', 'question_order', 'unit_number', 'question_type',
            'question_text', 'options', 'selected_option_index', 'correct_option_index',
            'written_answer', 'model_answer', 'explanation', 'is_correct',
            'marks_awarded', 'max_marks', 'ai_question_summary',
        ]


class StudentAttemptListSerializer(serializers.ModelSerializer):
    quiz_title = serializers.CharField(source='quiz_exam.title', read_only=True)
    exam_type = serializers.CharField(source='quiz_exam.exam_type', read_only=True)
    subject_id = serializers.IntegerField(source='quiz_exam.subject.id', read_only=True)
    subject_code = serializers.CharField(source='quiz_exam.subject.code', read_only=True)
    subject_title = serializers.CharField(source='quiz_exam.subject.title', read_only=True)
    branch_code = serializers.CharField(source='quiz_exam.subject.branch.code', read_only=True)
    semester_number = serializers.IntegerField(source='quiz_exam.subject.semester.number', read_only=True)
    college_code = serializers.SerializerMethodField()

    class Meta:
        model = StudentAttempt
        fields = [
            'id', 'quiz_exam_id', 'quiz_title', 'exam_type',
            'subject_id', 'subject_code', 'subject_title',
            'branch_code', 'semester_number', 'college_code',
            'student_name', 'roll_number', 'submitted_at',
            'time_taken_seconds', 'score_obtained', 'total_marks',
            'percentage', 'correct_count', 'wrong_count',
            'unanswered_count', 'grade', 'passed', 'is_sample',
        ]

    def get_college_code(self, obj):
        return obj.college.code if obj.college else 'GNITC'


class StudentAttemptDetailSerializer(StudentAttemptListSerializer):
    answers = AttemptAnswerDetailSerializer(many=True, read_only=True)

    class Meta(StudentAttemptListSerializer.Meta):
        fields = StudentAttemptListSerializer.Meta.fields + [
            'unit_breakdown', 'ai_summary', 'answers',
        ]


class ChatMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMessage
        fields = ['id', 'session_id', 'role', 'content', 'context', 'provider', 'created_at']
