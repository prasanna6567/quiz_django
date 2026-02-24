from django.contrib import admin
from .models import Subject, Topic, Question, Exam, ExamAttempt


class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)


class TopicAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'created_at')
    list_filter = ('subject',)
    search_fields = ('name', 'subject__name')
    ordering = ('subject', 'name')


class QuestionAdmin(admin.ModelAdmin):
    list_display = ('subject', 'topic', 'level', 'question_text', 'correct_option')
    list_filter = ('subject', 'topic', 'level')
    search_fields = ('question_text', 'subject__name', 'topic__name')
    ordering = ('subject', 'topic', 'level')
    
    fieldsets = (
        ('Question Details', {
            'fields': ('subject', 'topic', 'level', 'question_text')
        }),
        ('Options', {
            'fields': ('option1', 'option2', 'option3', 'option4', 'correct_option')
        }),
    )


class ExamAdmin(admin.ModelAdmin):
    list_display = ('title', 'exam_code', 'subject', 'topic', 'level', 'total_questions', 'duration_minutes', 'is_active', 'created_at')
    list_filter = ('is_active', 'subject', 'level', 'created_at')
    search_fields = ('title', 'exam_code', 'subject__name')
    ordering = ('-created_at',)
    readonly_fields = ('exam_code', 'created_at')
    
    fieldsets = (
        ('Exam Details', {
            'fields': ('title', 'is_active')
        }),
        ('Content', {
            'fields': ('subject', 'topic', 'level')
        }),
        ('Configuration', {
            'fields': ('total_questions', 'duration_minutes')
        }),
        ('System', {
            'fields': ('exam_code', 'created_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:  # Creating new exam
            from .views import generate_exam_code
            obj.exam_code = generate_exam_code()
        super().save_model(request, obj, form, change)


class ExamAttemptAdmin(admin.ModelAdmin):
    list_display = ('student', 'exam', 'score', 'total_questions', 'get_percentage', 'completed_at')
    list_filter = ('exam', 'completed_at', 'is_completed')
    search_fields = ('student__username', 'exam__title')
    ordering = ('-completed_at',)
    readonly_fields = ('exam', 'student', 'score', 'total_questions', 'started_at', 'completed_at', 'is_completed')
    
    def get_percentage(self, obj):
        return f"{obj.percentage}%"
    get_percentage.short_description = 'Percentage'
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False


admin.site.register(Subject, SubjectAdmin)
admin.site.register(Topic, TopicAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Exam, ExamAdmin)
admin.site.register(ExamAttempt, ExamAttemptAdmin)
