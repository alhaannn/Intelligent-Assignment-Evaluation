from django import forms
from .models import Assignment, Rubric, Submission


class RubricForm(forms.ModelForm):
    """Form for creating grading rubrics"""
    class Meta:
        model = Rubric
        fields = ['name', 'criteria']
        widgets = {
            'criteria': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-textarea',
                'placeholder': '{"Content": 50, "Grammar": 30, "Structure": 20}'
            })
        }
        labels = {
            'criteria': 'Criteria (JSON format)'
        }
        help_texts = {
            'criteria': 'Enter rubric criteria as JSON: {"Criteria Name": max_points}'
        }


class AssignmentForm(forms.ModelForm):
    """Form for creating assignments"""
    class Meta:
        model = Assignment
        fields = ['title', 'description', 'rubric', 'reference_text']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-textarea'}),
            'reference_text': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-textarea',
                'placeholder': 'Optional reference text for plagiarism comparison'
            })
        }
        labels = {
            'reference_text': 'Reference Text (Optional)'
        }


class SubmissionForm(forms.ModelForm):
    """Form for students to submit assignments"""
    class Meta:
        model = Submission
        fields = ['student_name', 'content']
        widgets = {
            'student_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter your name'
            }),
            'content': forms.Textarea(attrs={
                'rows': 12,
                'class': 'form-textarea',
                'placeholder': 'Paste your assignment content here...'
            })
        }
        labels = {
            'student_name': 'Student Name',
            'content': 'Assignment Content'
        }
