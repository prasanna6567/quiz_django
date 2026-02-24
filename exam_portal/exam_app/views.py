from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_http_methods
import random
import string
from datetime import timedelta

from .models import Exam, ExamAttempt, Question, Subject, Topic
from .forms import StudentRegistrationForm, ExamCodeForm, TeacherExamForm


def generate_exam_code():
    """Generate unique random exam code (6-8 characters, alphanumeric)"""
    while True:
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=7))
        if not Exam.objects.filter(exam_code=code).exists():
            return code


def home(request):
    """Home page"""
    # If user is authenticated and is a teacher, redirect to teacher dashboard
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('teacher_dashboard')
    # If user is authenticated and is a student, redirect to enter exam code
    elif request.user.is_authenticated:
        return redirect('enter_exam_code')
    
    context = {
        'total_exams': Exam.objects.filter(is_active=True).count(),
        'total_students': ExamAttempt.objects.values('student').distinct().count(),
    }
    return render(request, 'exam_app/home.html', context)


def register(request):
    """Student registration page"""
    if request.user.is_authenticated:
        return redirect('enter_exam_code')
    
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = StudentRegistrationForm()
    
    return render(request, 'exam_app/register.html', {'form': form})


def user_login(request):
    """Student login page"""
    if request.user.is_authenticated:
        return redirect('enter_exam_code')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('enter_exam_code')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'exam_app/login.html')


def teacher_login(request):
    """Teacher login page"""
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('teacher_dashboard')
        else:
            return redirect('enter_exam_code')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_staff:
                login(request, user)
                messages.success(request, f'Welcome back, Teacher {user.first_name or user.username}!')
                return redirect('teacher_dashboard')
            else:
                messages.error(request, 'Teacher account credentials not found. You are registered as a student.')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'exam_app/teacher_login.html')


@login_required(login_url='teacher_login')
def teacher_dashboard(request):
    """Teacher dashboard page"""
    if not request.user.is_staff:
        messages.error(request, 'Permission denied: teacher access only.')
        return redirect('home')
    
    # Get teacher statistics
    exams_created = Exam.objects.all().count()
    total_attempts = ExamAttempt.objects.all().count()
    recent_exams = Exam.objects.all().order_by('-created_at')[:5]
    recent_attempts = ExamAttempt.objects.all().order_by('-completed_at')[:10]
    
    context = {
        'exams_created': exams_created,
        'total_attempts': total_attempts,
        'recent_exams': recent_exams,
        'recent_attempts': recent_attempts,
    }
    return render(request, 'exam_app/teacher_dashboard.html', context)


@login_required(login_url='login')
def user_logout(request):
    """Logout user"""
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('home')


@login_required(login_url='login')
def enter_exam_code(request):
    """Enter exam code page"""
    # Get student's previous exams
    previous_exams = ExamAttempt.objects.filter(student=request.user).select_related('exam')
    
    if request.method == 'POST':
        form = ExamCodeForm(request.POST)
        if form.is_valid():
            exam_code = form.cleaned_data['exam_code']
            
            try:
                exam = Exam.objects.get(exam_code=exam_code, is_active=True)
                
                # Check if student has already attempted
                if ExamAttempt.objects.filter(exam=exam, student=request.user).exists():
                    messages.warning(request, 'You have already attempted this exam.')
                    return render(request, 'exam_app/enter_exam_code.html', {
                        'form': form,
                        'previous_exams': previous_exams
                    })
                
                # Store exam in session and redirect to exam
                request.session['exam_id'] = exam.id
                request.session['current_question_index'] = 0
                request.session['answers'] = {}
                request.session['exam_start_time'] = timezone.now().isoformat()
                
                return redirect('exam_question')
            
            except Exam.DoesNotExist:
                messages.error(request, 'Invalid exam code. Please try again.')
    else:
        form = ExamCodeForm()
    
    context = {
        'form': form,
        'previous_exams': previous_exams
    }
    return render(request, 'exam_app/enter_exam_code.html', context)


@login_required(login_url='login')
def exam_question(request):
    """Display exam questions"""
    exam_id = request.session.get('exam_id')
    current_index = request.session.get('current_question_index', 0)
    answers = request.session.get('answers', {})
    exam_start_time = request.session.get('exam_start_time')
    
    if not exam_id or not exam_start_time:
        messages.error(request, 'Invalid exam session. Please start again.')
        return redirect('enter_exam_code')
    
    exam = get_object_or_404(Exam, id=exam_id)
    
    # Check if time is up
    start_time = timezone.datetime.fromisoformat(exam_start_time)
    elapsed_minutes = (timezone.now() - start_time).total_seconds() / 60
    if elapsed_minutes > exam.duration_minutes:
        request.session['time_up'] = True
        return redirect('exam_review')
    
    # Get or initialize exam questions
    if 'question_ids' not in request.session:
        questions = Question.objects.filter(
            subject=exam.subject,
            topic=exam.topic,
            level=exam.level
        ).values_list('id', flat=True)
        
        questions = list(questions)
        if len(questions) < exam.total_questions:
            messages.error(request, 'Not enough questions available for this exam.')
            return redirect('enter_exam_code')
        
        selected_questions = random.sample(questions, exam.total_questions)
        request.session['question_ids'] = selected_questions
    
    question_ids = request.session['question_ids']
    
    if current_index >= len(question_ids):
        return redirect('exam_review')
    
    question = get_object_or_404(Question, id=question_ids[current_index])
    
    # Shuffle options
    options = list(zip(range(1, 5), question.get_options()))
    random.shuffle(options)
    
    # Store shuffled options mapping
    if 'option_mapping' not in request.session:
        request.session['option_mapping'] = {}
    request.session['option_mapping'][str(question.id)] = {str(opt[0]): original_pos for original_pos, opt in enumerate(options, 1)}
    
    context = {
        'exam': exam,
        'question': question,
        'options': options,
        'current_question': current_index + 1,
        'total_questions': len(question_ids),
        'progress_percentage': ((current_index + 1) / len(question_ids)) * 100,
        'selected_answer': answers.get(str(question.id)),
        'duration_minutes': exam.duration_minutes,
        'elapsed_minutes': int(elapsed_minutes),
    }
    
    return render(request, 'exam_app/exam_question.html', context)


@login_required(login_url='login')
@require_http_methods(["POST"])
def save_answer(request):
    """Save answer via AJAX"""
    exam_id = request.session.get('exam_id')
    question_id = request.POST.get('question_id')
    selected_option = request.POST.get('selected_option')
    
    if not exam_id or not question_id or not selected_option:
        return JsonResponse({'success': False, 'error': 'Invalid data'})
    
    if 'answers' not in request.session:
        request.session['answers'] = {}
    
    request.session['answers'][str(question_id)] = int(selected_option)
    request.session.modified = True
    
    return JsonResponse({'success': True})


@login_required(login_url='login')
def next_question(request):
    """Move to next question"""
    if request.session.get('exam_id'):
        current_index = request.session.get('current_question_index', 0)
        request.session['current_question_index'] = current_index + 1
    return redirect('exam_question')


@login_required(login_url='login')
def previous_question(request):
    """Move to previous question"""
    if request.session.get('exam_id'):
        current_index = request.session.get('current_question_index', 0)
        if current_index > 0:
            request.session['current_question_index'] = current_index - 1
    return redirect('exam_question')


@login_required(login_url='login')
def exam_review(request):
    """Review exam before final submission"""
    exam_id = request.session.get('exam_id')
    question_ids = request.session.get('question_ids')
    answers = request.session.get('answers', {})
    
    if not exam_id or not question_ids:
        messages.error(request, 'Invalid exam session.')
        return redirect('enter_exam_code')
    
    exam = get_object_or_404(Exam, id=exam_id)
    questions = Question.objects.filter(id__in=question_ids)
    
    review_data = []
    for idx, q_id in enumerate(question_ids, 1):
        question = questions.get(id=q_id)
        selected_option = answers.get(str(q_id))
        
        review_data.append({
            'number': idx,
            'question': question,
            'options': list(zip(range(1, 5), question.get_options())),
            'selected_option': selected_option,
            'correct_option': question.correct_option,
            'is_correct': selected_option == question.correct_option if selected_option else None,
        })
    
    context = {
        'exam': exam,
        'review_data': review_data,
        'total_answered': len(answers),
        'total_questions': len(question_ids),
    }
    
    return render(request, 'exam_app/review.html', context)


@login_required(login_url='login')
def submit_exam(request):
    """Submit exam and calculate score"""
    exam_id = request.session.get('exam_id')
    question_ids = request.session.get('question_ids')
    answers = request.session.get('answers', {})
    exam_start_time = request.session.get('exam_start_time')
    
    if not exam_id or not question_ids or not exam_start_time:
        messages.error(request, 'Invalid exam session.')
        return redirect('enter_exam_code')
    
    exam = get_object_or_404(Exam, id=exam_id)
    
    # Check if already attempted
    if ExamAttempt.objects.filter(exam=exam, student=request.user).exists():
        messages.warning(request, 'You have already submitted this exam.')
        return redirect('enter_exam_code')
    
    # Calculate score
    questions = Question.objects.filter(id__in=question_ids)
    score = 0
    
    for question in questions:
        selected_option = answers.get(str(question.id))
        if selected_option == question.correct_option:
            score += 1
    
    # Create exam attempt record
    start_time = timezone.datetime.fromisoformat(exam_start_time)
    attempt = ExamAttempt.objects.create(
        exam=exam,
        student=request.user,
        score=score,
        total_questions=len(question_ids),
        started_at=start_time,
        completed_at=timezone.now(),
        is_completed=True
    )
    
    # Clear session
    request.session['exam_id'] = None
    request.session['question_ids'] = None
    request.session['answers'] = None
    request.session['current_question_index'] = None
    request.session['exam_start_time'] = None
    request.session['time_up'] = False
    
    return redirect('exam_result', attempt_id=attempt.id)


@login_required(login_url='login')
def exam_result(request, attempt_id):
    """Display exam result"""
    attempt = get_object_or_404(ExamAttempt, id=attempt_id, student=request.user)
    
    # Get correct questions
    question_ids = Question.objects.filter(
        subject=attempt.exam.subject,
        topic=attempt.exam.topic,
        level=attempt.exam.level
    ).values_list('id', flat=True)
    
    time_taken = attempt.time_taken_minutes
    performance_message = get_performance_message(attempt.percentage)
    
    context = {
        'attempt': attempt,
        'percentage': attempt.percentage,
        'time_taken': time_taken,
        'performance_message': performance_message,
        'correct_answers': attempt.score,
        'incorrect_answers': attempt.total_questions - attempt.score,
    }
    
    return render(request, 'exam_app/result.html', context)


@login_required(login_url='login')
def leaderboard(request, exam_id):
    """Display exam leaderboard - top 10 students"""
    exam = get_object_or_404(Exam, id=exam_id)
    
    # Get top 10 attempts
    top_attempts = ExamAttempt.objects.filter(
        exam=exam,
        is_completed=True
    ).select_related('student').order_by('-score', '-completed_at')[:10]
    
    context = {
        'exam': exam,
        'top_attempts': top_attempts,
    }
    
    return render(request, 'exam_app/leaderboard.html', context)


def get_performance_message(percentage):
    """Get performance message based on percentage"""
    if percentage >= 90:
        return "Outstanding! Excellent performance!"
    elif percentage >= 80:
        return "Great job! Well done!"
    elif percentage >= 70:
        return "Good! You passed the exam!"
    elif percentage >= 60:
        return "Satisfactory! You can do better next time."
    elif percentage >= 50:
        return "Need improvement! Practice more."
    else:
        return "Keep practicing! You'll do better next time."



@login_required(login_url='login')
def create_exam(request):
    """Teacher view to create an exam and generate an exam code"""
    # Only allow staff users (teachers)
    if not request.user.is_staff:
        messages.error(request, 'Permission denied: teacher access only.')
        return redirect('home')

    if request.method == 'POST':
        form = TeacherExamForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            topic = form.cleaned_data['topic']
            level = form.cleaned_data['level']
            total_questions = form.cleaned_data['total_questions']
            duration_minutes = form.cleaned_data['duration_minutes']
            title = form.cleaned_data['title'] or f"{subject.name} - {level.capitalize()} Exam"

            # Check available questions
            available = Question.objects.filter(subject=subject, topic=topic, level=level).count()
            if available < total_questions:
                messages.error(request, f'Not enough questions available ({available}) for selected filters.')
            else:
                code = generate_exam_code()
                exam = Exam.objects.create(
                    title=title,
                    subject=subject,
                    topic=topic,
                    level=level,
                    total_questions=total_questions,
                    duration_minutes=duration_minutes,
                    exam_code=code,
                    is_active=True
                )
                messages.success(request, f'Exam created successfully. Code: {code}')
                return render(request, 'exam_app/create_exam.html', {'form': TeacherExamForm(), 'created': True, 'exam_code': code, 'exam': exam})
    else:
        form = TeacherExamForm()

    return render(request, 'exam_app/create_exam.html', {'form': form})
