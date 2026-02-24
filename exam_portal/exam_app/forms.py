from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class StudentRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'Email',
            'autocomplete': 'email'
        })
    )
    first_name = forms.CharField(
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'First Name'
        })
    )
    last_name = forms.CharField(
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Last Name'
        })
    )
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super(StudentRegistrationForm, self).__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Username',
            'autocomplete': 'username'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Password',
            'autocomplete': 'new-password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Confirm Password',
            'autocomplete': 'new-password'
        })
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email


class ExamCodeForm(forms.Form):
    exam_code = forms.CharField(
        max_length=10,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter Exam Code',
            'autocomplete': 'off'
        })
    )
    
    def clean_exam_code(self):
        exam_code = self.cleaned_data.get('exam_code').strip().upper()
        return exam_code


class TeacherExamForm(forms.Form):
    subject = forms.ModelChoiceField(
        queryset=None,
        required=True,
        widget=forms.Select(attrs={'class': 'form-input'})
    )
    topic = forms.ModelChoiceField(
        queryset=None,
        required=True,
        widget=forms.Select(attrs={'class': 'form-input'})
    )
    level = forms.ChoiceField(
        choices=[('easy', 'Easy'), ('medium', 'Medium'), ('hard', 'Hard')],
        required=True,
        widget=forms.Select(attrs={'class': 'form-input'})
    )
    total_questions = forms.IntegerField(
        min_value=1,
        required=True,
        widget=forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Number of questions'})
    )
    duration_minutes = forms.IntegerField(
        min_value=1,
        required=True,
        initial=10,
        widget=forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Duration in minutes'})
    )
    title = forms.CharField(
        max_length=300,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Exam title (optional)'})
    )

    def __init__(self, *args, **kwargs):
        from .models import Subject, Topic
        super(TeacherExamForm, self).__init__(*args, **kwargs)
        self.fields['subject'].queryset = Subject.objects.all()
        self.fields['topic'].queryset = Topic.objects.all()
