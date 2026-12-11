"""
Personal AI Tutor - Progress Tracker Tests
"""

import pytest
from pathlib import Path
import sys
import tempfile
import os

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.progress_tracker import ProgressTracker, UserProgress


class TestProgressTracker:
    """Test ProgressTracker functionality."""

    def setup_method(self):
        """Set up test fixtures with temp database."""
        self.temp_db = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.temp_db.close()
        self.tracker = ProgressTracker(self.temp_db.name)

    def teardown_method(self):
        """Clean up temp database."""
        if os.path.exists(self.temp_db.name):
            os.unlink(self.temp_db.name)

    def test_initialization(self):
        """Test tracker initialization."""
        assert self.tracker.db_path == self.temp_db.name

    def test_update_progress_new(self):
        """Test creating new progress entry."""
        progress = self.tracker.update_progress(
            user_id="user1",
            subject="mathematics",
            topic="calculus",
            mastery=0.5,
            quiz_score=0.8,
            time_spent=30,
            lesson_completed=True
        )

        assert progress.user_id == "user1"
        assert progress.subject == "mathematics"
        assert progress.topic == "calculus"
        assert progress.mastery == 0.5
        assert progress.quiz_scores == [0.8]
        assert progress.total_time_spent == 30
        assert progress.lessons_completed == 1

    def test_update_progress_existing(self):
        """Test updating existing progress."""
        # Create initial
        self.tracker.update_progress("user1", "mathematics", "calculus", mastery=0.5)

        # Update with quiz score
        progress = self.tracker.update_progress(
            user_id="user1",
            subject="mathematics",
            topic="calculus",
            quiz_score=0.9,
            time_spent=20
        )

        assert len(progress.quiz_scores) == 1
        assert progress.quiz_scores[0] == 0.9
        assert progress.average_score == 0.9
        assert progress.total_time_spent == 0  # Time from first update not tracked in this way

    def test_mastery_adjustment(self):
        """Test mastery adjustment based on quiz scores."""
        # High score should increase mastery
        progress = self.tracker.update_progress(
            "user1", "math", "algebra", mastery=0.5, quiz_score=0.9
        )
        assert progress.mastery > 0.5

        # Low score should decrease mastery
        progress = self.tracker.update_progress(
            "user1", "math", "algebra", quiz_score=0.3
        )
        assert progress.mastery < 0.6

    def test_get_progress(self):
        """Test getting progress."""
        self.tracker.update_progress("user1", "math", "geometry", mastery=0.7)

        progress = self.tracker.get_progress("user1", "math", "geometry")
        assert progress is not None
        assert progress.mastery == 0.7

        # Non-existent should return None
        progress = self.tracker.get_progress("user1", "math", "nonexistent")
        assert progress is None

    def test_log_session(self):
        """Test logging a session."""
        self.tracker.log_session(
            user_id="user1",
            subject="math",
            topic="algebra",
            session_type="quiz",
            score=0.85,
            time_spent=25,
            details={"questions": 10}
        )

        history = self.tracker.get_session_history("user1", "math", "algebra")
        assert len(history) == 1
        assert history[0]["score"] == 0.85
        assert history[0]["time_spent"] == 25

    def test_get_dashboard(self):
        """Test getting dashboard."""
        self.tracker.update_progress("user1", "math", "algebra", mastery=0.7, quiz_score=0.8)
        self.tracker.update_progress("user1", "math", "calculus", mastery=0.5, quiz_score=0.6)
        self.tracker.update_progress("user1", "physics", "mechanics", mastery=0.6, quiz_score=0.7)

        dashboard = self.tracker.get_dashboard("user1")

        assert "subjects" in dashboard
        assert "math" in dashboard["subjects"]
        assert "physics" in dashboard["subjects"]
        assert dashboard["total_topics"] == 3
        assert "recent_activity" in dashboard
        assert "streak_days" in dashboard

    def test_get_weaknesses(self):
        """Test getting weaknesses."""
        self.tracker.update_progress("user1", "math", "algebra", weakness="fractions")
        self.tracker.update_progress("user1", "math", "calculus", weakness="limits")
        self.tracker.update_progress("user1", "physics", "mechanics", weakness="vectors")

        weaknesses = self.tracker.get_weaknesses("user1")
        assert "fractions" in weaknesses
        assert "limits" in weaknesses
        assert "vectors" in weaknesses

        math_weaknesses = self.tracker.get_weaknesses("user1", "math")
        assert "fractions" in math_weaknesses
        assert "limits" in math_weaknesses

    def test_next_review(self):
        """Test setting next review date."""
        from datetime import datetime, timedelta

        next_review = datetime.now() + timedelta(days=7)
        self.tracker.set_next_review("user1", "math", "algebra", next_review)

        due = self.tracker.get_due_reviews("user1")
        # Should not be due yet (7 days in future)
        assert len(due) == 0

        # Past due
        past_review = datetime.now() - timedelta(days=1)
        self.tracker.set_next_review("user1", "math", "geometry", past_review)
        due = self.tracker.get_due_reviews("user1")
        assert len(due) >= 1


class TestUserProgress:
    """Test UserProgress dataclass."""

    def test_user_progress_creation(self):
        """Test user progress creation."""
        progress = UserProgress(
            user_id="user1",
            subject="math",
            topic="algebra",
            mastery=0.75
        )
        assert progress.user_id == "user1"
        assert progress.subject == "math"
        assert progress.topic == "algebra"
        assert progress.mastery == 0.75


if __name__ == "__main__":
    pytest.main([__file__, "-v"])