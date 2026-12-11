"""
Personal AI Tutor - Tutor Engine Tests
"""

import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.tutor_engine import TutorEngine, Lesson, Session


class TestTutorEngine:
    """Test TutorEngine functionality."""

    def setup_method(self):
        """Set up test fixtures."""
        self.engine = TutorEngine()

    def test_initialization(self):
        """Test engine initialization."""
        assert self.engine.config is not None
        assert self.engine.knowledge_base is not None
        assert "mathematics" in self.engine.knowledge_base

    def test_start_session(self):
        """Test starting a tutoring session."""
        session = self.engine.start_session("mathematics", "calculus", "intermediate")

        assert isinstance(session, Session)
        assert session.subject == "mathematics"
        assert session.topic == "calculus"
        assert session.level == "intermediate"
        assert session.current_lesson is not None
        assert session.current_lesson.subject == "mathematics"
        assert session.current_lesson.topic == "calculus"

    def test_get_lesson(self):
        """Test getting lesson for session."""
        session = self.engine.start_session("mathematics", "calculus", "intermediate")
        lesson = self.engine.get_lesson(session)

        assert isinstance(lesson, Lesson)
        assert lesson.topic == "calculus"

    def test_submit_answer_correct(self):
        """Test submitting correct answer."""
        session = self.engine.start_session("mathematics", "calculus", "intermediate")

        # Get the first lesson which has exercises
        lesson = session.current_lesson
        if lesson.exercises:
            exercise = lesson.exercises[0]
            correct_answer = exercise.get("answer", "")

            result = self.engine.submit_answer(session, correct_answer)

            assert result["correct"] is True
            assert "Correct" in result["feedback"]

    def test_submit_answer_incorrect(self):
        """Test submitting incorrect answer."""
        session = self.engine.start_session("mathematics", "calculus", "intermediate")

        result = self.engine.submit_answer(session, "wrong answer")

        assert result["correct"] is False
        assert "Incorrect" in result["feedback"]

    def test_get_progress(self):
        """Test getting session progress."""
        session = self.engine.start_session("mathematics", "calculus", "intermediate")
        progress = self.engine.get_progress(session)

        assert "lesson" in progress
        assert "progress_percent" in progress
        assert "completed_objectives" in progress
        assert "remaining_objectives" in progress


class TestLesson:
    """Test Lesson dataclass."""

    def test_lesson_creation(self):
        """Test lesson creation."""
        lesson = Lesson(
            id="test-001",
            subject="mathematics",
            topic="calculus",
            subtopic="limits",
            level="intermediate",
            objectives=["Understand limits", "Evaluate limits"],
            content={"explanation": "Limits describe behavior..."},
            exercises=[{"question": "Test?", "answer": "42"}],
            estimated_time=45
        )
        assert lesson.id == "test-001"
        assert lesson.topic == "calculus"
        assert len(lesson.objectives) == 2


class TestSession:
    """Test Session dataclass."""

    def test_session_creation(self):
        """Test session creation."""
        from datetime import datetime
        session = Session(
            id="sess-001",
            subject="mathematics",
            topic="calculus",
            level="intermediate",
            start_time=datetime.now()
        )
        assert session.subject == "mathematics"
        assert session.completed_objectives == []
        assert session.quiz_scores == []


if __name__ == "__main__":
    pytest.main([__file__, "-v"])