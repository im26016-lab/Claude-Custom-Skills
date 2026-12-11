"""
Personal AI Tutor - Quiz Generator Tests
"""

import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.quiz_generator import QuizGenerator, Question, Quiz, QuestionType, BloomLevel


class TestQuizGenerator:
    """Test QuizGenerator functionality."""

    def setup_method(self):
        """Set up test fixtures."""
        self.generator = QuizGenerator()

    def test_initialization(self):
        """Test generator initialization."""
        assert self.generator.question_bank is not None
        assert "calculus_limits" in self.generator.question_bank
        assert "calculus_derivatives" in self.generator.question_bank

    def test_create_quiz_calculus_limits(self):
        """Test creating quiz for calculus limits."""
        quiz = self.generator.create_quiz("mathematics", "limits", "adaptive", count=5)

        assert isinstance(quiz, Quiz)
        assert quiz.subject == "mathematics"
        assert quiz.topic == "limits"
        assert len(quiz.questions) <= 5
        assert quiz.time_limit == 30

    def test_create_quiz_calculus_derivatives(self):
        """Test creating quiz for calculus derivatives."""
        quiz = self.generator.create_quiz("mathematics", "derivatives", "medium", count=3)

        assert quiz.topic == "derivatives"
        assert len(quiz.questions) <= 3

    def test_question_types(self):
        """Test different question types exist."""
        quiz = self.generator.create_quiz("mathematics", "limits", count=10)

        types = set(q.type for q in quiz.questions)
        assert QuestionType.MCQ in types
        assert QuestionType.SHORT_ANSWER in types

    def test_bloom_levels(self):
        """Test Bloom's taxonomy levels."""
        quiz = self.generator.create_quiz("mathematics", "limits", count=10)

        levels = set(q.bloom_level for q in quiz.questions)
        assert BloomLevel.REMEMBER in levels
        assert BloomLevel.UNDERSTAND in levels
        assert BloomLevel.APPLY in levels

    def test_grade_quiz_correct(self):
        """Test grading quiz with all correct answers."""
        quiz = self.generator.create_quiz("mathematics", "limits", count=3)

        # Get correct answers
        answers = {}
        for q in quiz.questions:
            answers[q.id] = q.answer

        result = self.generator.grade_quiz(quiz, answers)

        assert result["score"] == 1.0
        assert result["correct"] == 3
        assert result["passed"] is True

    def test_grade_quiz_incorrect(self):
        """Test grading quiz with incorrect answers."""
        quiz = self.generator.create_quiz("mathematics", "limits", count=3)

        answers = {q.id: "wrong" for q in quiz.questions}

        result = self.generator.grade_quiz(quiz, answers)

        assert result["score"] == 0.0
        assert result["correct"] == 0
        assert result["passed"] is False

    def test_grade_quiz_partial(self):
        """Test grading quiz with partial correct answers."""
        quiz = self.generator.create_quiz("mathematics", "limits", count=3)

        answers = {}
        for i, q in enumerate(quiz.questions):
            if i == 0:
                answers[q.id] = q.answer  # First correct
            else:
                answers[q.id] = "wrong"

        result = self.generator.grade_quiz(quiz, answers)

        assert result["score"] == pytest.approx(1/3)
        assert result["correct"] == 1

    def test_analyze_performance(self):
        """Test performance analysis."""
        quiz = self.generator.create_quiz("mathematics", "limits", count=3)

        answers = {q.id: q.answer for q in quiz.questions}
        analysis = self.generator.analyze_performance(quiz, answers)

        assert "overall_score" in analysis
        assert "bloom_analysis" in analysis
        assert "topic_analysis" in analysis
        assert "weaknesses" in analysis
        assert "recommendations" in analysis


class TestQuestion:
    """Test Question dataclass."""

    def test_question_creation(self):
        """Test question creation."""
        q = Question(
            id="test-001",
            type=QuestionType.MCQ,
            bloom_level=BloomLevel.REMEMBER,
            question="What is 2+2?",
            options=["3", "4", "5", "6"],
            answer="4",
            explanation="Basic addition",
            difficulty=0.2,
            topic="arithmetic",
            subtopic="addition"
        )
        assert q.id == "test-001"
        assert q.type == QuestionType.MCQ
        assert q.bloom_level == BloomLevel.REMEMBER


class TestQuiz:
    """Test Quiz dataclass."""

    def test_quiz_creation(self):
        """Test quiz creation."""
        quiz = Quiz(
            id="quiz-001",
            subject="mathematics",
            topic="algebra",
            difficulty="adaptive",
            questions=[],
            time_limit=30
        )
        assert quiz.subject == "mathematics"
        assert quiz.difficulty == "adaptive"
        assert quiz.passing_score == 0.7


if __name__ == "__main__":
    pytest.main([__file__, "-v"])