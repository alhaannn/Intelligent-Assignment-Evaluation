from django.contrib import admin
from .models import Rubric, Assignment, Submission, ReferenceDataset


@admin.register(Rubric)
class RubricAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'rubric', 'created_at']
    list_filter = ['rubric', 'created_at']
    search_fields = ['title', 'description']


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'assignment', 'total_score', 'is_flagged', 'submitted_at']
    list_filter = ['assignment', 'is_flagged', 'submitted_at']
    search_fields = ['student_name', 'content']
    readonly_fields = ['submitted_at', 'relevance_score', 'total_score', 'feedback',
                      'justification', 'plagiarism_similarity']


@admin.register(ReferenceDataset)
class ReferenceDatasetAdmin(admin.ModelAdmin):
    list_display = ['assignment', 'source_label', 'created_at']
    list_filter = ['assignment', 'created_at']
    search_fields = ['source_label', 'content']
