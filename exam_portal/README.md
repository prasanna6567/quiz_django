# Online Exam Management System

A complete web-based Online Exam Management System built with Django, HTML, CSS, and JavaScript.

## Features

### System Overview
- **Two Role System**: Teachers (Admin) and Students (Users)
- **Authentication**: Django built-in authentication with user registration and login
- **Question Bank**: Organize questions by Subject, Topic, and Difficulty Level
- **Exam Creation**: Teachers can create exams with unique codes
- **Exam Attempt**: Students can take exams using exam codes
- **Scoring**: Automatic score calculation and storage
- **Leaderboard**: View top 10 performers for each exam
- **Session Management**: Secure session-based exam tracking

### Core Functionality

#### Student Features
- User registration with email validation
- Login/Logout functionality
- Enter exam using unique code
- Take timed exams with multiple choice questions
- View questions one at a time with progress tracking
- Countdown timer with auto-submit when time runs out
- Review answers before final submission
- View results with detailed analytics
- View exam history
- Compete on leaderboards

#### Teacher Features (Admin Panel)
- Create subjects and topics
- Add questions with multiple choice options
- Create exams (auto-generates unique exam codes)
- Publish/deactivate exams
- View all exam attempts and scores
- Monitor student performance

### Technical Features
- CSRF protection on all forms
- Login required decorators on protected pages
- Prevent multiple attempts for same exam
- Session-based exam state management
- Smooth animations and transitions
- Glassmorphism UI design
- Responsive layout
- Security features:
  - Disable copy/paste during exam
  - Disable right-click during exam
  - Prevent back button abuse
  - Secure random exam code generation

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- SQLite3 (included with Python)

### Step 1: Navigate to Project Directory
```bash
cd e:\django_quiz\exam_portal
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Django
```bash
pip install django
```

### Step 4: Run Migrations (Already Done)
Migrations have been created and applied. Database is ready!

### Step 5: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin account:
- Username: (e.g., admin)
- Email: (e.g., admin@example.com)
- Password: (secure password)

### Step 6: Start Development Server
```bash
python manage.py runserver
```

The server will start at: `http://127.0.0.1:8000/`

---

## Usage Guide

### For Teachers/Admin

1. **Access Admin Panel**
   - Go to: http://127.0.0.1:8000/admin/
   - Login with superuser credentials

2. **Create Subject**
   - Navigate to Subjects
   - Click "Add Subject"
   - Enter subject name (e.g., "Mathematics", "Science")

3. **Create Topic**
   - Navigate to Topics
   - Click "Add Topic"
   - Select Subject
   - Enter topic name (e.g., "Algebra", "Physics")

4. **Add Questions**
   - Navigate to Questions
   - Click "Add Question"
   - Select Subject and Topic
   - Choose Difficulty Level (Easy/Medium/Hard)
   - Enter question text
   - Enter all 4 options
   - Select correct option

5. **Create Exam**
   - Navigate to Exams
   - Click "Add Exam"
   - Enter exam title
   - Select Subject and Topic
   - Select Difficulty Level
   - Enter total number of questions
   - Enter duration in minutes
   - Click Save (Exam Code will be auto-generated)
   - Share the exam code with students

### For Students

1. **Register**
   - Go to: http://127.0.0.1:8000/register/
   - Fill in personal details (First Name, Last Name optional)
   - Create username and password
   - Click Register

2. **Login**
   - Go to: http://127.0.0.1:8000/login/
   - Enter credentials
   - Click Login

3. **Enter Exam Code**
   - Click "Take Exam" or go to: http://127.0.0.1:8000/enter-code/
   - Enter the exam code provided by teacher
   - Click "Start Exam"

4. **Take Exam**
   - Read the question carefully
   - Click on an option to select answer
   - System auto-advances to next question after selection
   - Use Previous/Next buttons to navigate
   - Monitor the countdown timer
   - Click "Review Answers" on last question

5. **Review Answers**
   - Review all questions before submission
   - You can still change answers
   - Click "Submit Exam" when ready

6. **View Results**
   - See your score and percentage
   - View time taken
   - See correct vs incorrect answers
   - Get performance feedback

7. **View Leaderboard**
   - Click "View Leaderboard" after exam
   - See top 10 performers
   - Compare your score with others

---

## Database Models

### Subject
- name (CharField, unique)
- created_at (DateTimeField)

### Topic
- subject (ForeignKey to Subject)
- name (CharField)
- created_at (DateTimeField)
- Unique together: (subject, name)

### Question
- subject (ForeignKey to Subject)
- topic (ForeignKey to Topic)
- level (CharField: easy/medium/hard)
- question_text (TextField)
- option1-4 (CharField)
- correct_option (IntegerField: 1-4)
- created_at (DateTimeField)

### Exam
- title (CharField)
- subject (ForeignKey to Subject)
- topic (ForeignKey to Topic)
- level (CharField)
- total_questions (IntegerField)
- duration_minutes (IntegerField)
- exam_code (CharField, unique, auto-generated)
- is_active (BooleanField)
- created_at (DateTimeField)

### ExamAttempt
- exam (ForeignKey to Exam)
- student (ForeignKey to User)
- score (IntegerField)
- total_questions (IntegerField)
- started_at (DateTimeField)
- completed_at (DateTimeField)
- is_completed (BooleanField)
- percentage (Property)
- time_taken_minutes (Property)

---

## URL Routes

| Route | View | Purpose |
|-------|------|---------|
| `/` | home | Home page |
| `/register/` | register | Student registration |
| `/login/` | user_login | Student login |
| `/logout/` | user_logout | Student logout |
| `/enter-code/` | enter_exam_code | Enter exam code |
| `/exam/question/` | exam_question | Display exam question |
| `/exam/save-answer/` | save_answer | Save answer (AJAX) |
| `/exam/next/` | next_question | Move to next question |
| `/exam/previous/` | previous_question | Move to previous question |
| `/exam/review/` | exam_review | Review answers page |
| `/exam/submit/` | submit_exam | Submit exam and calculate score |
| `/exam/result/<id>/` | exam_result | Display result |
| `/leaderboard/<id>/` | leaderboard | Show leaderboard |
| `/admin/` | admin | Django admin panel |

---

## Project Structure

```
exam_portal/
├── manage.py
├── db.sqlite3
│
├── exam_portal/
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL configuration
│   ├── wsgi.py
│   ├── asgi.py
│   └── __init__.py
│
├── exam_app/
│   ├── migrations/           # Database migrations
│   ├── templates/exam_app/   # HTML templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── enter_exam_code.html
│   │   ├── exam_question.html
│   │   ├── review.html
│   │   ├── result.html
│   │   └── leaderboard.html
│   │
│   ├── static/exam_app/      # Static files
│   │   └── css/
│   │       └── style.css
│   │
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── urls.py               # App URL routes
│   ├── forms.py              # Django forms
│   ├── admin.py              # Admin configuration
│   └── __init__.py
```

---

## File Descriptions

### models.py
Defines the database schema:
- Subject, Topic, Question, Exam, ExamAttempt models
- Relationships between models
- Custom methods (percentage calculation, time taken)

### views.py
Contains all view functions:
- Authentication views (register, login, logout)
- Exam management views
- Session-based question handling
- Score calculation and result display

### forms.py
Django forms for:
- Student registration
- Exam code entry
- Form validation

### urls.py
URL routing configuration for exam_app

### admin.py
admin configurations for all models:
- Display options
- Filtering
- Searching
- Read-only fields
- Auto exam code generation

### Templates
HTML templates with:
- Base template for consistent layout
- Responsive design
- Form handling
- Modal alerts
- Progress tracking
- Timer display
- Result cards
- Leaderboard tables

### style.css
Comprehensive styling with:
- Gradient animated background
- Glassmorphism effects
- Smooth animations
- Responsive grid layouts
- Hover effects
- Mobile optimization

---

## Security Features

1. **CSRF Protection**: All forms include CSRF tokens
2. **Login Required**: Protected views use @login_required decorator
3. **Session Management**: Exam state stored in server-side sessions
4. **Unique Exam Code**: Auto-generated 7-character alphanumeric code
5. **Prevent Multiple Attempts**: Database unique constraint on (exam, student)
6. **Client-side Security**:
   - Disable copy/paste during exam
   - Disable right-click context menu
   - Prevent browser back button during exam
   - Warn before page unload during exam

---

## Tips & Best Practices

### For Teachers
1. **Create question banks first** before creating exams
2. **Use appropriate difficulty levels** for better exam balance
3. **Set reasonable durations** (typically 1-2 minutes per question)
4. **Mix difficulty levels** in exams for better assessment
5. **Track student performance** through admin panel

### For Students
1. **Read questions carefully** before selecting answers
2. **Watch the timer** and manage time wisely
3. **Review answers** before final submission
4. **Take practice exams** to get familiar with the interface
5. **Check leaderboard** for motivation and benchmarking

---

## Troubleshooting

### Server won't start
```bash
# Check if port 8000 is in use
# Try a different port
python manage.py runserver 8001
```

### Static files not loading
```bash
# Collect static files
python manage.py collectstatic --noinput
```

### Database issues
```bash
# Delete db.sqlite3 and run fresh migrations
python manage.py migrate
```

### Login issues
```bash
# Create a new superuser
python manage.py createsuperuser
```

---

## Performance Optimization

- Queries are optimized with `select_related()` and `prefetch_related()`
- Session-based state management reduces database queries
- Static files are minified
- Database indexes on frequently queried fields

---

## Future Enhancements

1. **PDF Reports** - Generate exam reports as PDF
2. **Email Notifications** - Send results via email
3. **Mobile App** - React Native or Flutter app
4. **Analytics Dashboard** - Detailed performance analytics
5. **Question Import/Export** - Bulk import questions from Excel/CSV
6. **Negative Marking** - Option for wrong answers to reduce score
7. **Question Randomization** - Already implemented
8. **Practice Mode** - Extra practice exams with answer explanations
9. **Two-Factor Authentication** - Enhanced security
10. **Multichoice Questions** - Support for multiple correct answers

---

## Support & Contact

For issues or questions:
1. Check the troubleshooting section
2. Review Django documentation: https://docs.djangoproject.com/
3. Check code comments for implementation details

---

## License

This project is provided as-is for educational purposes.

---

## Version

**Version 1.0** - February 2026
- Initial release with all core features
- Django 5.2.11
- Python 3.8+

---

## Quick Commands

```bash
# Start server
python manage.py runserver

# Create superuser
python manage.py createsuperuser

# Make migrations
python manage.py makemigrations

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Open Django shell
python manage.py shell

# Run tests (if any)
python manage.py test

# Flush database (WARNING: Deletes all data)
python manage.py flush
```

---

**Happy Exam Conducting!** 📝
