from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Assignment, Submission, Rubric
from .forms import AssignmentForm, RubricForm, SubmissionForm
from .services.ai_grader import grade_submission as ai_grade_submission
from .services.plagiarism import comprehensive_plagiarism_check
from .services.analytics import (
    get_dashboard_stats,
    get_score_distribution,
    get_assignment_statistics,
    identify_outliers,
    get_top_performers,
    get_needs_improvement
)


def home(request):
    """Home page - list all available assignments"""
    assignments = Assignment.objects.all()
    return render(request, 'home.html', {'assignments': assignments})


def create_assignment(request):
    """Create a new assignment with rubric"""
    if request.method == 'POST':
        # First handle rubric creation if needed
        rubric_id = request.POST.get('rubric')
        rubric_name = request.POST.get('rubric_name')
        rubric_criteria = request.POST.get('rubric_criteria')

        # If creating new rubric
        if rubric_name and rubric_criteria:
            try:
                import json
                criteria = json.loads(rubric_criteria)
                rubric = Rubric.objects.create(name=rubric_name, criteria=criteria)
            except json.JSONDecodeError:
                messages.error(request, 'Invalid JSON format for rubric criteria.')
                return render(request, 'create_assignment.html', {
                    'rubric_form': RubricForm(),
                    'assignment_form': AssignmentForm()
                })
        else:
            rubric = get_object_or_404(Rubric, id=rubric_id)

        # Create assignment
        assignment_form = AssignmentForm(request.POST)
        if assignment_form.is_valid():
            assignment = assignment_form.save(commit=False)
            assignment.rubric = rubric
            assignment.save()
            messages.success(request, f'Assignment "{assignment.title}" created successfully!')
            return redirect('home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        rubric_form = RubricForm()
        assignment_form = AssignmentForm()

    rubrics = Rubric.objects.all()
    return render(request, 'create_assignment.html', {
        'rubric_form': rubric_form,
        'assignment_form': assignment_form,
        'rubrics': rubrics
    })


def submit_assignment(request, assignment_id):
    """Submit an assignment for grading"""
    assignment = get_object_or_404(Assignment, id=assignment_id)

    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.assignment = assignment
            submission.max_score = sum(assignment.rubric.criteria.values())

            # AI Grading
            grading_results = ai_grade_submission(submission)
            submission.relevance_score = grading_results['relevance']
            submission.total_score = grading_results['score']
            submission.feedback = grading_results['feedback']
            submission.justification = grading_results['justification']

            # Save first to get ID for plagiarism check
            submission.save()

            # Plagiarism Detection
            plagiarism_results = comprehensive_plagiarism_check(submission)
            submission.plagiarism_similarity = plagiarism_results['overall_similarity']
            submission.is_flagged = plagiarism_results['is_flagged']
            submission.save()

            if submission.is_flagged:
                messages.warning(request, 'Assignment submitted but flagged for review due to high similarity.')
            else:
                messages.success(request, 'Assignment submitted and graded successfully!')
            return redirect('results', submission_id=submission.id)
    else:
        form = SubmissionForm()

    return render(request, 'submit.html', {
        'assignment': assignment,
        'form': form
    })


def results(request, submission_id):
    """Display grading results for a submission"""
    submission = get_object_or_404(Submission, id=submission_id)
    return render(request, 'results.html', {'submission': submission})


def dashboard(request):
    """Analytics dashboard showing all submissions and enhanced stats"""
    submissions = Submission.objects.all()
    rubrics = Rubric.objects.all()
    assignments = Assignment.objects.all()

    # Enhanced analytics
    stats = get_dashboard_stats()
    score_distribution = get_score_distribution()
    outliers = identify_outliers(submissions)
    top_performers = get_top_performers(5)
    needs_improvement = get_needs_improvement(5)

    # Get per-assignment statistics
    assignment_stats = {}
    for assignment in assignments:
        assignment_stats[assignment.id] = get_assignment_statistics(assignment.id)

    return render(request, 'dashboard.html', {
        'stats': stats,
        'submissions': submissions,
        'rubrics': rubrics,
        'assignments': assignments,
        'score_distribution': score_distribution,
        'outliers': outliers,
        'top_performers': top_performers,
        'needs_improvement': needs_improvement,
        'assignment_stats': assignment_stats
    })
