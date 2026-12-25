from django.contrib import admin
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


class SyllabusUnitInline(admin.TabularInline):
    model = SyllabusUnit
    extra = 0


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 0


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'location', 'regulation', 'order')
    search_fields = ('code', 'name', 'location')


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'short_desc', 'order')
    filter_horizontal = ('colleges',)
    search_fields = ('code', 'name')


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('number', 'year_label', 'label', 'book_color')
    ordering = ('number',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'branch', 'semester', 'category', 'credits', 'regulation')
    list_filter = ('branch', 'semester', 'category', 'regulation')
    search_fields = ('code', 'jntuh_code', 'title')
    inlines = [SyllabusUnitInline]


@admin.register(QuestionBankItem)
class QuestionBankItemAdmin(admin.ModelAdmin):
    list_display = ('subject', 'unit_number', 'marks', 'difficulty', 'is_important')
    list_filter = ('difficulty', 'marks', 'is_important', 'subject__branch')
    search_fields = ('question_text', 'subject__title', 'subject__code')


@admin.register(QuizExam)
class QuizExamAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'exam_type', 'duration_minutes', 'total_marks', 'difficulty', 'is_active')
    list_filter = ('exam_type', 'difficulty', 'is_active', 'subject__branch', 'subject__semester')
    search_fields = ('title', 'subject__title', 'subject__code')
    inlines = [QuestionInline]


@admin.register(StudentAttempt)
class StudentAttemptAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'roll_number', 'quiz_exam', 'percentage', 'grade', 'passed', 'submitted_at', 'is_sample')
    list_filter = ('grade', 'passed', 'is_sample', 'college', 'branch')
    search_fields = ('student_name', 'roll_number', 'quiz_exam__title')


@admin.register(AttemptAnswer)
class AttemptAnswerAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'question', 'is_correct', 'marks_awarded')
    list_filter = ('is_correct',)


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('session_id', 'role', 'provider', 'created_at')
    list_filter = ('role', 'provider')
