"""
Analytics Service
Provides statistics and metrics for grading consistency and fairness
"""
import statistics
from collections import defaultdict
from ..models import Submission, Assignment


def get_dashboard_stats():
    """
    Get overall statistics for the dashboard
    Returns dictionary with key metrics
    """
    submissions = Submission.objects.all()

    if not submissions.exists():
        return {
            'total': 0,
            'avg_score': 0,
            'flagged': 0,
            'consistency': 0,
            'total_assignments': Assignment.objects.count()
        }

    scores = [s.total_score for s in submissions]

    stats_data = {
        'total': len(submissions),
        'avg_score': round(statistics.mean(scores), 2) if scores else 0,
        'flagged': submissions.filter(is_flagged=True).count(),
        'total_assignments': Assignment.objects.count()
    }

    # Consistency: lower standard deviation = more consistent grading
    if len(scores) > 1:
        stats_data['consistency'] = round(statistics.stdev(scores), 2)
    else:
        stats_data['consistency'] = 0

    return stats_data


def get_score_distribution():
    """
    Get distribution of scores across all submissions
    Returns dictionary with score ranges and counts
    """
    submissions = Submission.objects.all()

    distribution = defaultdict(int)

    for submission in submissions:
        score = submission.total_score

        if score >= 90:
            distribution['90-100'] += 1
        elif score >= 80:
            distribution['80-89'] += 1
        elif score >= 70:
            distribution['70-79'] += 1
        elif score >= 60:
            distribution['60-69'] += 1
        elif score >= 50:
            distribution['50-59'] += 1
        else:
            distribution['0-49'] += 1

    return dict(distribution)


def get_assignment_statistics(assignment_id):
    """
    Get detailed statistics for a specific assignment
    Returns dictionary with various metrics
    """
    submissions = Submission.objects.filter(assignment_id=assignment_id)

    if not submissions.exists():
        return None

    scores = [s.total_score for s in submissions]
    relevance_scores = [s.relevance_score for s in submissions]

    stats = {
        'submission_count': len(submissions),
        'score_mean': round(statistics.mean(scores), 2) if scores else 0,
        'score_median': round(statistics.median(scores), 2) if scores else 0,
        'score_min': round(min(scores), 2) if scores else 0,
        'score_max': round(max(scores), 2) if scores else 0,
        'score_std_dev': round(statistics.stdev(scores), 2) if len(scores) > 1 else 0,
        'avg_relevance': round(statistics.mean(relevance_scores), 2) if relevance_scores else 0,
        'flagged_count': submissions.filter(is_flagged=True).count()
    }

    return stats


def identify_outliers(submissions=None):
    """
    Identify outlier submissions that may need manual review
    Uses z-score method to detect anomalies
    Returns list of outlier submissions
    """
    if submissions is None:
        submissions = Submission.objects.all()

    if submissions.count() < 4:
        return []  # Not enough data to detect outliers

    scores = [s.total_score for s in submissions]

    if len(scores) < 2:
        return []

    mean_score = statistics.mean(scores)
    std_dev = statistics.stdev(scores)

    if std_dev == 0:
        return []

    # Z-score threshold of 2 (roughly 2 standard deviations from mean)
    outliers = []
    for submission in submissions:
        z_score = (submission.total_score - mean_score) / std_dev
        if abs(z_score) > 2:
            outliers.append({
                'submission': submission,
                'z_score': round(z_score, 2),
                'reason': 'Low' if z_score < -2 else 'High'
            })

    return outliers


def get_consistency_metrics():
    """
    Analyze grading consistency across different assignments
    Returns metrics about how consistent grading is
    """
    assignments = Assignment.objects.all()

    if not assignments.exists():
        return {
            'avg_std_dev': 0,
            'consistency_rating': 'N/A',
            'assignments_analyzed': 0
        }

    std_devs = []

    for assignment in assignments:
        stats = get_assignment_statistics(assignment.id)
        if stats and stats['score_std_dev'] > 0:
            std_devs.append(stats['score_std_dev'])

    if not std_devs:
        return {
            'avg_std_dev': 0,
            'consistency_rating': 'Excellent',
            'assignments_analyzed': 0
        }

    avg_std_dev = statistics.mean(std_devs)

    # Lower std dev = more consistent
    if avg_std_dev < 5:
        consistency_rating = 'Excellent'
    elif avg_std_dev < 10:
        consistency_rating = 'Good'
    elif avg_std_dev < 15:
        consistency_rating = 'Fair'
    else:
        consistency_rating = 'Needs Review'

    return {
        'avg_std_dev': round(avg_std_dev, 2),
        'consistency_rating': consistency_rating,
        'assignments_analyzed': len(std_devs)
    }


def get_fairness_metrics():
    """
    Analyze grading fairness metrics
    Checks for bias patterns in scoring
    """
    submissions = Submission.objects.all()

    if not submissions.exists():
        return {
            'score_variance': 0,
            'pass_rate': 0,
            'fairness_index': 0
        }

    scores = [s.total_score for s in submissions]

    # Variance in scores (lower = more consistent)
    variance = statistics.variance(scores) if len(scores) > 1 else 0

    # Pass rate (assuming 60 is passing)
    passing = sum(1 for s in scores if s >= 60)
    pass_rate = (passing / len(scores) * 100) if scores else 0

    # Fairness index: inverse of variance, normalized
    fairness_index = max(0, 100 - variance)  # Higher is better

    return {
        'score_variance': round(variance, 2),
        'pass_rate': round(pass_rate, 2),
        'fairness_index': round(fairness_index, 2)
    }


def get_top_performers(limit=5):
    """Get top performing submissions"""
    return Submission.objects.order_by('-total_score')[:limit]


def get_needs_improvement(limit=5):
    """Get submissions that need improvement"""
    return Submission.objects.filter(total_score__lt=60).order_by('total_score')[:limit]


def get_rubric_effectiveness(rubric):
    """
    Analyze how effectively a rubric is distributing grades
    Returns metrics about rubric performance
    """
    submissions = Submission.objects.filter(assignment__rubric=rubric)

    if not submissions.exists():
        return None

    scores = [s.total_score for s in submissions]

    return {
        'total_graded': len(submissions),
        'avg_score': round(statistics.mean(scores), 2) if scores else 0,
        'score_range': round(max(scores) - min(scores), 2) if len(scores) > 1 else 0,
        'distinct_scores': len(set(scores))
    }
