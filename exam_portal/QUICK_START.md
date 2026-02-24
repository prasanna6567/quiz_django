# QUICK START GUIDE

Get the Online Exam Portal running in 5 minutes!

## 🚀 Quick Setup

### Step 1: Navigate to project directory
```bash
cd e:\django_quiz\exam_portal
```

### Step 2: Start the development server
```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

### Step 3: Open in browser
- **Homepage**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

---

## 📋 Default Credentials

**Admin/Superuser**: Not yet created (see below)

### Create Your First Admin Account
```bash
python manage.py createsuperuser
```

Follow the prompts:
```
Username: admin
Email: admin@example.com
Password: [enter password]
```

---

## 🎯 Quick Test Flow

### Option 1: Using Sample Data (Easiest)
Sample data is already loaded! Exam codes ready to use:
- **Algebra Basics Test**: `TCTE310`
- **Physics Fundamentals**: `DEQZDXB`

### Option 2: Create Your Own Exam

#### Step 1: Login to Admin
- Go to: http://127.0.0.1:8000/admin/
- Click "Log in"
- Use admin credentials you created

#### Step 2: Create Subject (if needed)
- Click "Subjects" in left menu
- Click "Add Subject"
- Enter name: "My Subject"
- Click "Save"

#### Step 3: Create Topic (if needed)
- Click "Topics" in left menu
- Click "Add Topic"
- Select subject you created
- Enter name: "My Topic"
- Click "Save"

#### Step 4: Add Questions
- Click "Questions" in left menu
- Click "Add Question"
- Select Subject and Topic
- Choose difficulty (easy/medium/hard)
- Enter question text
- Fill all 4 options
- Select correct option
- Click "Save"

#### Step 5: Create Exam
- Click "Exams" in left menu
- Click "Add Exam"
- Fill in details:
  - Title: "My First Exam"
  - Subject: (select one)
  - Topic: (select one)
  - Level: "easy"
  - Total Questions: 3-5
  - Duration Minutes: 10
- Click "Save"
- **Exam Code will be auto-generated!**

---

## 👨‍🎓 Student Testing

### Step 1: Register as Student
- Go to: http://127.0.0.1:8000/register/
- Fill in details:
  - First Name: (optional)
  - Last Name: (optional)
  - Email: student@example.com
  - Username: student1
  - Password: (create one)
  - Confirm Password: (same)
- Click "Register"

### Step 2: Login
- Go to: http://127.0.0.1:8000/login/
- Use credentials you created
- Click "Login"

### Step 3: Take Exam
- Click "Take Exam"
- Enter exam code (e.g., `TCTE310`)
- Click "Start Exam"
- Select answers
- Click "Next" to move forward
- On last question, click "Review Answers"
- Review and click "Submit Exam"
- See your results!

### Step 4: View Leaderboard
- After exam, click "View Leaderboard"
- See your ranking!

---

## 📂 Main Files Explained

```
exam_portal/
├── manage.py                    # Django management script
├── db.sqlite3                   # Database (SQLite)
├── README.md                    # Full documentation
├── QUICK_START.md              # This file
├── populate_sample_data.py      # Load sample data
│
├── exam_portal/
│   ├── settings.py             # Configuration
│   ├── urls.py                 # Main URL routes
│   └── ...
│
└── exam_app/
    ├── models.py               # Database models
    ├── views.py                # Logic and views
    ├── urls.py                 # App routes
    ├── forms.py                # Forms
    ├── admin.py                # Admin setup
    ├── templates/              # HTML files
    │   └── exam_app/
    │       ├── base.html
    │       ├── home.html
    │       ├── register.html
    │       ├── login.html
    │       ├── enter_exam_code.html
    │       ├── exam_question.html
    │       ├── review.html
    │       ├── result.html
    │       └── leaderboard.html
    └── static/                 # CSS & JS
        └── exam_app/css/
            └── style.css
```

---

## 🔧 Common Commands

```bash
# Start server
python manage.py runserver

# Start on different port
python manage.py runserver 8001

# Create admin account
python manage.py createsuperuser

# Load sample data
python populate_sample_data.py

# Make database changes
python manage.py makemigrations

# Apply database changes
python manage.py migrate

# Open Django shell (for queries)
python manage.py shell

# View all questions created
python manage.py shell
>>> from exam_app.models import Question
>>> Question.objects.count()
>>> exit()
```

---

## 🌐 Important URLs

| URL | Purpose |
|-----|---------|
| http://127.0.0.1:8000/ | Home page |
| http://127.0.0.1:8000/admin/ | Admin panel |
| http://127.0.0.1:8000/register/ | Student registration |
| http://127.0.0.1:8000/login/ | Student login |
| http://127.0.0.1:8000/enter-code/ | Enter exam code |
| http://127.0.0.1:8000/exam/question/ | Active exam (when in exam) |
| http://127.0.0.1:8000/exam/review/ | Review answers |

---

## ❓ FAQ

**Q: Where are exam codes?**
A: Admin creates exams, codes auto-generate. Check admin panel under Exams.

**Q: Can students see answers after submission?**
A: Yes, they see results with percentages and time taken.

**Q: What if time runs out?**
A: Exam auto-submits with whatever answers were selected.

**Q: Can a student take same exam twice?**
A: No, database prevents duplicate attempts. Show leaderboard instead.

**Q: How to reset everything?**
A: Delete db.sqlite3 and run `python manage.py migrate` again.

**Q: How to add more questions?**
A: Go to admin → Questions → Add Question

**Q: Can I edit an exam after creation?**
A: Yes, in admin panel, but changing total_questions won't affect existing attempts.

---

## 🎨 Features at a Glance

✅ Student Registration & Login
✅ Exam Code Entry
✅ Timed Exams with Countdown
✅ Multiple Choice Questions
✅ Progress Tracking
✅ Auto Submit on Time Out
✅ Answer Review Before Submit
✅ Instant Results
✅ Leaderboard
✅ Exam History
✅ Beautiful Gradient UI
✅ Responsive Design
✅ Security Features:
  - CSRF Protection
  - Copy/Paste Disabled During Exam
  - Right-click Disabled During Exam
  - Back Button Prevention

---

## 🚨 Troubleshooting

**Server won't start?**
```bash
# Try different port
python manage.py runserver 8001
```

**Static files not loading (CSS)?**
```bash
python manage.py collectstatic --noinput
```

**Database error?**
```bash
# Start fresh
del db.sqlite3
python manage.py migrate
```

**Forgot admin password?**
```bash
python manage.py createsuperuser
```

---

## 📞 Need Help?

1. Check full **README.md** for detailed documentation
2. Check inline code comments
3. Django docs: https://docs.djangoproject.com/

---

## ✨ You're Ready!

The system is fully functional. Start by:
1. Creating admin account
2. Testing with sample data
3. Creating your own exams
4. Inviting students to take exams

**Happy Exam Teaching!** 📝

---

**Last Updated**: February 2026
**Version**: 1.0
