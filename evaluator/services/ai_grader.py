"""
AI Grading Service
Handles text preprocessing, semantic analysis, and automated grading
"""
import re
import json
from collections import Counter


def preprocess_text(text):
    """
    Clean and extract features from text for analysis
    Returns dictionary with processed text and metrics
    """
    if not text:
        return {
            'cleaned': '',
            'word_count': 0,
            'sentence_count': 0,
            'unique_words': 0,
            'keywords': []
        }

    # Remove extra whitespace and normalize
    text = re.sub(r'\s+', ' ', text).strip()

    # Convert to lowercase for analysis
    text_lower = text.lower()

    # Tokenize into words
    words = text_lower.split()

    # Remove common stop words (basic list)
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
        'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
        'could', 'should', 'may', 'might', 'must', 'shall', 'can', 'this',
        'that', 'these', 'those', 'it', 'its', 'i', 'you', 'he', 'she', 'we',
        'they', 'what', 'which', 'who', 'when', 'where', 'why', 'how'
    }

    # Filter out stop words and short words
    meaningful_words = [w for w in words if w not in stop_words and len(w) > 2]

    # Count sentences (rough approximation)
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    sentences += [s.strip() for s in text.split('!') if s.strip()]
    sentences += [s.strip() for s in text.split('?') if s.strip()]

    # Get most common keywords
    word_counts = Counter(meaningful_words)
    top_keywords = [word for word, count in word_counts.most_common(15)]

    return {
        'cleaned': text,
        'word_count': len(words),
        'sentence_count': len(sentences),
        'unique_words': len(set(words)),
        'meaningful_words': meaningful_words,
        'keywords': top_keywords,
        'avg_word_length': sum(len(w) for w in words) / len(words) if words else 0
    }


def analyze_semantics(submission_text, assignment_description):
    """
    Analyze semantic similarity between submission and assignment description
    Uses keyword overlap as a simple relevance metric
    """
    sub_processed = preprocess_text(submission_text)
    desc_processed = preprocess_text(assignment_description)

    sub_keywords = set(sub_processed['keywords'])
    desc_keywords = set(desc_processed['keywords'])

    # Calculate overlap
    if not desc_keywords:
        return 0.5  # Default if no description keywords

    overlap = sub_keywords & desc_keywords
    relevance = len(overlap) / len(desc_keywords)

    return min(max(relevance, 0), 1)  # Clamp between 0 and 1


def calculate_content_quality(submission_text):
    """
    Calculate basic content quality metrics
    Returns score based on length, vocabulary diversity, and structure
    """
    processed = preprocess_text(submission_text)

    metrics = {
        'length_score': 0,
        'vocabulary_score': 0,
        'structure_score': 0
    }

    # Length score (optimal: 200-500 words)
    word_count = processed['word_count']
    if word_count >= 500:
        metrics['length_score'] = 1.0
    elif word_count >= 200:
        metrics['length_score'] = 0.8
    elif word_count >= 100:
        metrics['length_score'] = 0.6
    elif word_count >= 50:
        metrics['length_score'] = 0.4
    else:
        metrics['length_score'] = 0.2

    # Vocabulary diversity (unique words / total words)
    if word_count > 0:
        diversity = processed['unique_words'] / word_count
        metrics['vocabulary_score'] = min(diversity * 1.5, 1.0)
    else:
        metrics['vocabulary_score'] = 0

    # Structure score (sentences and average length)
    sentence_count = processed['sentence_count']
    if sentence_count >= 10:
        metrics['structure_score'] = 1.0
    elif sentence_count >= 5:
        metrics['structure_score'] = 0.7
    elif sentence_count >= 3:
        metrics['structure_score'] = 0.5
    else:
        metrics['structure_score'] = 0.3

    # Overall quality score
    quality_score = (
        metrics['length_score'] * 0.4 +
        metrics['vocabulary_score'] * 0.3 +
        metrics['structure_score'] * 0.3
    )

    return quality_score, metrics


def heuristic_scoring(submission_text, rubric_criteria, assignment_description):
    """
    Score submission using heuristic methods (fallback when AI unavailable)
    Returns tuple: (criteria_scores_dict, total_score)
    """
    quality_score, quality_metrics = calculate_content_quality(submission_text)
    relevance = analyze_semantics(submission_text, assignment_description)

    criteria_scores = {}
    total = 0

    for criteria, max_points in rubric_criteria.items():
        # Adjust score based on criteria name
        criteria_lower = criteria.lower()

        if 'content' in criteria_lower or 'quality' in criteria_lower:
            # Base on content quality
            score = max_points * quality_score
        elif 'relevance' in criteria_lower or 'topic' in criteria_lower:
            # Base on semantic relevance
            score = max_points * relevance
        elif 'grammar' in criteria_lower or 'writing' in criteria_lower:
            # Base on vocabulary score
            score = max_points * quality_metrics['vocabulary_score']
        elif 'structure' in criteria_lower or 'organization' in criteria_lower:
            # Base on structure score
            score = max_points * quality_metrics['structure_score']
        elif 'originality' in criteria_lower:
            # Base on unique words ratio
            processed = preprocess_text(submission_text)
            if processed['word_count'] > 0:
                originality = processed['unique_words'] / processed['word_count']
                score = max_points * min(originality * 1.5, 1.0)
            else:
                score = max_points * 0.3
        else:
            # Generic scoring based on overall quality
            score = max_points * (quality_score * 0.6 + relevance * 0.4)

        criteria_scores[criteria] = round(score, 2)
        total += score

    return criteria_scores, round(total, 2)


def generate_feedback(submission, criteria_scores, quality_metrics):
    """
    Generate constructive feedback based on scoring
    """
    feedback_lines = []

    # Rubric-based feedback
    for criteria, score in criteria_scores.items():
        percentage = (score / max(criteria_scores.values(), default=1)) * 100
        if percentage >= 80:
            feedback_lines.append(f"✓ {criteria}: Excellent work ({score} points)")
        elif percentage >= 60:
            feedback_lines.append(f"○ {criteria}: Good effort ({score} points)")
        else:
            feedback_lines.append(f"⚠ {criteria}: Needs improvement ({score} points)")

    # Improvement suggestions
    suggestions = []

    processed = preprocess_text(submission.content)

    if processed['word_count'] < 100:
        suggestions.append("Consider adding more detail and examples to strengthen your response.")

    if processed['sentence_count'] < 5:
        suggestions.append("Try to organize your thoughts into more complete sentences.")

    if quality_metrics.get('vocabulary_score', 0) < 0.5:
        suggestions.append("Use a more varied vocabulary to express your ideas.")

    if suggestions:
        feedback_lines.append("\n💡 Suggestions for improvement:")
        for suggestion in suggestions:
            feedback_lines.append(f"   • {suggestion}")

    return "\n".join(feedback_lines)


def generate_justification(criteria_scores, total_score, relevance_score):
    """
    Generate explanation for the assigned grade
    """
    justification_parts = [
        f"Total Score: {total_score}/100",
        f"Content Relevance: {relevance_score:.1f}%",
        "",
        "This score was determined by evaluating the submission against the rubric criteria:",
    ]

    for criteria, score in criteria_scores.items():
        justification_parts.append(f"- {criteria}: {score} points")

    justification_parts.append("\nGrading is based on automated analysis of content quality, semantic relevance to the assignment topic, and adherence to the specified rubric.")

    return "\n".join(justification_parts)


def grade_submission(submission):
    """
    Main grading function - orchestrates the entire grading process
    Returns dictionary with all grading results
    """
    rubric = submission.assignment.rubric.criteria
    submission_text = submission.content
    assignment_description = submission.assignment.description

    # Preprocess and analyze
    processed = preprocess_text(submission_text)
    quality_score, quality_metrics = calculate_content_quality(submission_text)
    relevance = analyze_semantics(submission_text, assignment_description)

    # Score using heuristics
    criteria_scores, total_score = heuristic_scoring(
        submission_text, rubric, assignment_description
    )

    # Generate feedback
    feedback = generate_feedback(submission, criteria_scores, quality_metrics)

    # Generate justification
    justification = generate_justification(
        criteria_scores, total_score, relevance * 100
    )

    return {
        'relevance': round(relevance * 100, 2),
        'score': total_score,
        'feedback': feedback,
        'justification': justification,
        'similarity': 0  # Will be updated by plagiarism check
    }
