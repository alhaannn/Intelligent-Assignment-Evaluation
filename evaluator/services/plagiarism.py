"""
Plagiarism Detection Service
Uses sequence matching and similarity algorithms to detect potential plagiarism
"""
from difflib import SequenceMatcher
from ..models import ReferenceDataset


def check_similarity(text1, text2):
    """
    Calculate similarity between two texts using sequence matching
    Returns value between 0 (no similarity) and 1 (identical)
    """
    if not text1 or not text2:
        return 0.0

    # Normalize texts
    text1 = ' '.join(text1.lower().split())
    text2 = ' '.join(text2.lower().split())

    # Use SequenceMatcher for similarity ratio
    return SequenceMatcher(None, text1, text2).ratio()


def check_word_overlap(text1, text2):
    """
    Check word-level overlap between texts
    Returns Jaccard similarity coefficient
    """
    if not text1 or not text2:
        return 0.0

    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())

    if not words1 or not words2:
        return 0.0

    # Jaccard similarity: intersection / union
    intersection = words1 & words2
    union = words1 | words2

    return len(intersection) / len(union) if union else 0.0


def detect_plagiarism(submission):
    """
    Check submission against reference dataset for plagiarism
    Returns maximum similarity score found
    """
    refs = ReferenceDataset.objects.filter(assignment=submission.assignment)

    if not refs.exists():
        # No reference samples to compare against
        return 0.0

    max_similarity = 0.0
    matching_ref = None

    for ref in refs:
        # Check both sequence and word overlap
        seq_sim = check_similarity(submission.content, ref.content)
        word_sim = check_word_overlap(submission.content, ref.content)

        # Use average of both methods
        combined_sim = (seq_sim + word_sim) / 2

        if combined_sim > max_similarity:
            max_similarity = combined_sim
            matching_ref = ref

    return max_similarity


def check_against_reference_text(submission):
    """
    Check submission against assignment's reference text
    Returns similarity score
    """
    if not submission.assignment.reference_text:
        return 0.0

    return check_similarity(
        submission.content,
        submission.assignment.reference_text
    )


def comprehensive_plagiarism_check(submission):
    """
    Perform comprehensive plagiarism check
    Returns dictionary with all similarity scores
    """
    ref_dataset_score = detect_plagiarism(submission)
    ref_text_score = check_against_reference_text(submission)

    # Also check against other submissions for the same assignment
    other_submissions = submission.assignment.submissions.exclude(id=submission.id)

    max_submission_sim = 0.0
    if other_submissions.exists():
        for other in other_submissions:
            sim = check_similarity(submission.content, other.content)
            max_submission_sim = max(max_submission_sim, sim)

    # Overall similarity is the maximum of all checks
    overall_similarity = max(ref_dataset_score, ref_text_score, max_submission_sim)

    return {
        'reference_dataset_similarity': round(ref_dataset_score, 4),
        'reference_text_similarity': round(ref_text_score, 4),
        'max_submission_similarity': round(max_submission_sim, 4),
        'overall_similarity': round(overall_similarity, 4),
        'is_flagged': overall_similarity > 0.8  # Flag if >80% similar
    }
