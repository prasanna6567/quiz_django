from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('teacher-login/', views.teacher_login, name='teacher_login'),
    path('teacher-dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('logout/', views.user_logout, name='logout'),
    path('enter-code/', views.enter_exam_code, name='enter_exam_code'),
    path('teacher/create-exam/', views.create_exam, name='create_exam'),
    path('exam/question/', views.exam_question, name='exam_question'),
    path('exam/save-answer/', views.save_answer, name='save_answer'),
    path('exam/next/', views.next_question, name='next_question'),
    path('exam/previous/', views.previous_question, name='previous_question'),
    path('exam/review/', views.exam_review, name='exam_review'),
    path('exam/submit/', views.submit_exam, name='submit_exam'),
    path('exam/result/<int:attempt_id>/', views.exam_result, name='exam_result'),
    path('leaderboard/<int:exam_id>/', views.leaderboard, name='leaderboard'),
]
