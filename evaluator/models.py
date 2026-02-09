from django.db import models


class Rubric(models.Model):
    """Grading rubric with criteria and point values"""
    name = models.CharField(max_length=200)
    criteria = models.JSONField(default=dict)  # {"criteria_name": max_points}
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class Assignment(models.Model):
    """Assignment with description and associated rubric"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    rubric = models.ForeignKey(Rubric, on_delete=models.CASCADE)
    reference_text = models.TextField(blank=True, help_text="For plagiarism comparison")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class Submission(models.Model):
    """Student assignment submission with grading results"""
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student_name = models.CharField(max_length=100)
    content = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    # Grading results
    relevance_score = models.FloatField(default=0, help_text="Content relevance percentage")
    total_score = models.FloatField(default=0)
    max_score = models.FloatField(default=100)
    feedback = models.TextField(blank=True)
    justification = models.TextField(blank=True, help_text="Explanation for the grade")
    plagiarism_similarity = models.FloatField(default=0, help_text="Similarity percentage (0-1)")
    is_flagged = models.BooleanField(default=False, help_text="Flagged for manual review")

    def __str__(self):
        return f"{self.student_name} - {self.assignment.title}"

    class Meta:
        ordering = ['-submitted_at']


class ReferenceDataset(models.Model):
    """Sample assignments for plagiarism detection"""
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='reference_samples')
    content = models.TextField()
    source_label = models.CharField(max_length=100, help_text="e.g., 'sample1', 'past_submission'")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.assignment.title} - {self.source_label}"

    class Meta:
        ordering = ['-created_at']
