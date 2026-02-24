from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Subject(models.Model):
    name = models.CharField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']


class Topic(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='topics')
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.subject.name} - {self.name}"
    
    class Meta:
        ordering = ['subject', 'name']
        unique_together = ['subject', 'name']


class Question(models.Model):
    LEVEL_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]
    
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='questions')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='questions')
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES)
    question_text = models.TextField()
    option1 = models.CharField(max_length=500)
    option2 = models.CharField(max_length=500)
    option3 = models.CharField(max_length=500)
    option4 = models.CharField(max_length=500)
    correct_option = models.IntegerField(choices=[(1, 'Option 1'), (2, 'Option 2'), (3, 'Option 3'), (4, 'Option 4')])
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.subject.name} - {self.level} - {self.question_text[:50]}"
    
    def get_options(self):
        return [self.option1, self.option2, self.option3, self.option4]
    
    class Meta:
        ordering = ['subject', 'topic', 'level']


class Exam(models.Model):
    title = models.CharField(max_length=300)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='exams')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='exams')
    level = models.CharField(max_length=10)
    total_questions = models.IntegerField()
    duration_minutes = models.IntegerField()
    exam_code = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.title} ({self.exam_code})"
    
    class Meta:
        ordering = ['-created_at']


class ExamAttempt(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='attempts')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exam_attempts')
    score = models.IntegerField()
    total_questions = models.IntegerField()
    started_at = models.DateTimeField()
    completed_at = models.DateTimeField()
    is_completed = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.student.username} - {self.exam.title}"
    
    @property
    def percentage(self):
        if self.total_questions == 0:
            return 0
        return round((self.score / self.total_questions) * 100, 2)
    
    @property
    def time_taken_minutes(self):
        diff = self.completed_at - self.started_at
        return int(diff.total_seconds() // 60)
    
    class Meta:
        ordering = ['-completed_at']
        unique_together = ['exam', 'student']
