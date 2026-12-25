from django.db import models


class College(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=150)
    affiliation = models.CharField(max_length=160, default='JNTUH Affiliated • Autonomous')
    regulation = models.CharField(max_length=30, default='R22')
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=30, default='landmark')
    accent_color = models.CharField(max_length=20, default='#8B6E4E')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'code']

    def __str__(self):
        return f"{self.code} — {self.location}"


class Branch(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    short_desc = models.CharField(max_length=200)
    icon = models.CharField(max_length=30, default='laptop')
    accent_bg = models.CharField(max_length=20, default='#EFF6FF')
    accent_color = models.CharField(max_length=20, default='#2563EB')
    colleges = models.ManyToManyField(College, related_name='branches', blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'code']
        verbose_name_plural = 'Branches'

    def __str__(self):
        return f"{self.code} — {self.name}"


class Semester(models.Model):
    number = models.PositiveSmallIntegerField(unique=True)
    year = models.PositiveSmallIntegerField()
    year_label = models.CharField(max_length=30)
    label = models.CharField(max_length=40)
    book_color = models.CharField(max_length=20, default='green')

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"{self.year_label} • {self.label}"


class Subject(models.Model):
    CATEGORY_CHOICES = [
        ('Core', 'Professional Core'),
        ('Elective', 'Professional Elective'),
        ('Basic Science', 'Basic Science'),
        ('Engineering Science', 'Engineering Science'),
        ('Humanities', 'Humanities & Management'),
        ('Lab', 'Laboratory / Practical'),
    ]

    code = models.CharField(max_length=30)
    jntuh_code = models.CharField(max_length=30, blank=True)
    title = models.CharField(max_length=200)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='subjects')
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name='subjects')
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='Core')
    credits = models.DecimalField(max_digits=3, decimal_places=1, default=3.0)
    regulation = models.CharField(max_length=30, default='JNTUH R22')
    icon = models.CharField(max_length=30, default='book')
    icon_bg = models.CharField(max_length=20, default='#EFF6FF')
    icon_color = models.CharField(max_length=20, default='#2563EB')
    overview = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['semester__number', 'order', 'code']
        unique_together = ('branch', 'semester', 'code')

    def __str__(self):
        return f"{self.code} - {self.title} ({self.branch.code} Sem {self.semester.number})"


class SyllabusUnit(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='syllabus_units')
    unit_number = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=220)
    topics = models.JSONField(default=list)
    summary = models.TextField(blank=True)

    class Meta:
        ordering = ['unit_number']
        unique_together = ('subject', 'unit_number')

    def __str__(self):
        return f"{self.subject.code} Unit {self.unit_number}: {self.title}"


class QuestionBankItem(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='question_bank')
    unit_number = models.PositiveSmallIntegerField(default=1)
    question_text = models.TextField()
    answer_text = models.TextField()
    ai_summary = models.TextField(blank=True)
    marks = models.PositiveSmallIntegerField(default=10)
    difficulty = models.CharField(max_length=15, choices=DIFFICULTY_CHOICES, default='Medium')
    tags = models.JSONField(default=list)
    is_important = models.BooleanField(default=True)

    class Meta:
        ordering = ['unit_number', '-is_important', 'id']

    def __str__(self):
        return f"{self.subject.code} U{self.unit_number} ({self.marks}M): {self.question_text[:50]}"


class QuizExam(models.Model):
    TYPE_CHOICES = [
        ('quiz', 'Active Quiz'),
        ('exam', 'Subject-Wise Examination'),
        ('unit_test', 'Unit Mastery Test'),
    ]
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='quizzes_exams')
    title = models.CharField(max_length=220)
    exam_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='quiz')
    description = models.TextField(blank=True)
    unit_scope = models.PositiveSmallIntegerField(null=True, blank=True, help_text='Null = Full Syllabus (Units 1-5)')
    duration_minutes = models.PositiveSmallIntegerField(default=15)
    total_marks = models.FloatField(default=10)
    pass_percentage = models.PositiveSmallIntegerField(default=40)
    difficulty = models.CharField(max_length=15, choices=DIFFICULTY_CHOICES, default='Medium')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['exam_type', 'unit_scope', 'id']

    def __str__(self):
        return f"{self.subject.code} — {self.title} ({self.get_exam_type_display()})"


class Question(models.Model):
    QTYPE_CHOICES = [
        ('mcq', 'Multiple Choice (MCQ)'),
        ('short', 'Short / Descriptive Answer'),
    ]

    quiz_exam = models.ForeignKey(QuizExam, on_delete=models.CASCADE, related_name='questions')
    order = models.PositiveIntegerField(default=0)
    unit_number = models.PositiveSmallIntegerField(default=1)
    question_type = models.CharField(max_length=15, choices=QTYPE_CHOICES, default='mcq')
    text = models.TextField()
    options = models.JSONField(default=list, blank=True)
    correct_option_index = models.SmallIntegerField(null=True, blank=True)
    model_answer = models.TextField(blank=True)
    keywords = models.JSONField(default=list, blank=True)
    explanation = models.TextField(blank=True)
    marks = models.FloatField(default=1.0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"Q{self.order} ({self.quiz_exam.subject.code}): {self.text[:55]}"


class StudentAttempt(models.Model):
    quiz_exam = models.ForeignKey(QuizExam, on_delete=models.CASCADE, related_name='attempts')
    college = models.ForeignKey(College, on_delete=models.SET_NULL, null=True, blank=True, related_name='attempts')
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True, related_name='attempts')
    student_name = models.CharField(max_length=120, default='Guest Student')
    roll_number = models.CharField(max_length=40, blank=True, db_index=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    time_taken_seconds = models.PositiveIntegerField(default=0)
    score_obtained = models.FloatField(default=0)
    total_marks = models.FloatField(default=0)
    percentage = models.FloatField(default=0)
    correct_count = models.PositiveIntegerField(default=0)
    wrong_count = models.PositiveIntegerField(default=0)
    unanswered_count = models.PositiveIntegerField(default=0)
    grade = models.CharField(max_length=5, default='F')
    passed = models.BooleanField(default=False)
    unit_breakdown = models.JSONField(default=dict)
    ai_summary = models.JSONField(default=dict)
    is_sample = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.student_name} — {self.quiz_exam.title} ({self.percentage:.1f}%)"


class AttemptAnswer(models.Model):
    attempt = models.ForeignKey(StudentAttempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='attempt_answers')
    selected_option_index = models.SmallIntegerField(null=True, blank=True)
    written_answer = models.TextField(blank=True)
    is_correct = models.BooleanField(default=False)
    marks_awarded = models.FloatField(default=0)
    ai_question_summary = models.JSONField(default=dict)

    class Meta:
        ordering = ['question__order', 'id']

    def __str__(self):
        return f"Attempt {self.attempt_id} Q{self.question.order} ({'OK' if self.is_correct else 'X'})"


class ChatMessage(models.Model):
    ROLE_CHOICES = [
        ('user', 'User'),
        ('assistant', 'Assistant'),
    ]

    session_id = models.CharField(max_length=120, db_index=True)
    role = models.CharField(max_length=15, choices=ROLE_CHOICES)
    content = models.TextField()
    context = models.JSONField(default=dict, blank=True)
    provider = models.CharField(max_length=20, default='fallback')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at', 'id']

    def __str__(self):
        return f"[{self.session_id[:10]}] {self.role}: {self.content[:40]}"
