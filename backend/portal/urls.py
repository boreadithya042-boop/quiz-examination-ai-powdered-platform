from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health_check, name='health-check'),
    path('colleges/', views.list_colleges, name='list-colleges'),
    path('colleges/<str:college_ref>/branches/', views.list_branches, name='list-branches'),
    path('semesters/', views.list_semesters, name='list-semesters'),
    path('subjects/', views.list_subjects, name='list-subjects'),
    path('subjects/<int:pk>/', views.subject_detail, name='subject-detail'),
    path('quizzes/<int:pk>/', views.quiz_exam_detail, name='quiz-detail'),
    path('quizzes/<int:pk>/submit/', views.submit_quiz_exam, name='quiz-submit'),
    path('attempts/', views.list_attempts, name='list-attempts'),
    path('attempts/<int:pk>/', views.attempt_detail, name='attempt-detail'),
    path('attempts/<int:pk>/regenerate-ai/', views.regenerate_attempt_ai, name='attempt-regenerate-ai'),
    path('questions/<int:pk>/ai-summary/', views.question_bank_ai_summary, name='qb-ai-summary'),
    path('dashboard/', views.dashboard_analytics, name='dashboard-analytics'),
    path('dashboard/ai-insights/', views.dashboard_ai_insights, name='dashboard-ai-insights'),
    path('ai/chat/', views.ai_chat, name='ai-chat'),
]
