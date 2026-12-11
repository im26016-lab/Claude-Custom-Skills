"""
Personal AI Tutor - Spaced Repetition Tests
"""

import pytest
from pathlib import Path
import sys
import tempfile
import os
from datetime import datetime, timedelta

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.spaced_repetition import (
    SpacedRepetitionScheduler, ReviewItem, ReviewSession, SM2_INTERVALS
)


class TestSpacedRepetitionScheduler:
    """Test SpacedRepetitionScheduler functionality."""

    def setup_method(self):
        """Set up test fixtures with temp database."""
        self.temp_db = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.temp_db.close()
        self.scheduler = SpacedRepetitionScheduler(self.temp_db.name)

    def teardown_method(self):
        """Clean up temp database."""
        if os.path.exists(self.temp_db.name):
            os.unlink(self.temp_db.name)

    def test_add_item(self):
        """Test adding a review item."""
        item = self.scheduler.add_item(
            user_id="user1",
            subject="mathematics",
            topic="calculus",
            subtopic="limits",
            question="What is lim(x→0) sin(x)/x?",
            answer="1"
        )

        assert isinstance(item, ReviewItem)
        assert item.user_id == "user1"
        assert item.subject == "mathematics"
        assert item.topic == "calculus"
        assert item.interval_index == 0
        assert item.ease_factor == 2.5

    def test_get_due_items(self):
        """Test getting due items."""
        # Add item due now
        self.scheduler.add_item("user1", "math", "algebra", "quadratics", "Q1", "A1")
        self.scheduler.add_item("user2", "math", "calc", "derivs", "Q2", "A2")

        due = self.scheduler.get_due_items("user1", limit=10)
        assert len(due) == 1
        assert due[0].user_id == "user1"

    def test_review_item_failed(self):
        """Test reviewing item with failure (quality < 3)."""
        item = self.scheduler.add_item("user1", "math", "algebra", "quadratics", "Q", "A")

        # Review with quality 0 (complete failure)
        reviewed = self.scheduler.review_item(item, quality=0)

        assert reviewed.interval_index == 0
        assert reviewed.repetitions == 0
        assert reviewed.ease_factor < 2.5
        assert reviewed.next_review <= datetime.now() + timedelta(days=2)

    def test_review_item_passed_first(self):
        """Test reviewing item passed on first repetition."""
        item = self.scheduler.add_item("user1", "math", "algebra", "quadratics", "Q", "A")

        reviewed = self.scheduler.review_item(item, quality=4)

        assert reviewed.interval_index == 0
        assert reviewed.repetitions == 1
        assert reviewed.next_review > datetime.now()

    def test_review_item_passed_second(self):
        """Test reviewing item passed on second repetition."""
        item = self.scheduler.add_item("user1", "math", "algebra", "quadratics", "Q", "A")

        # First pass
        self.scheduler.review_item(item, quality=4)
        # Second pass
        reviewed = self.scheduler.review_item(item, quality=4)

        assert reviewed.interval_index == 1
        assert reviewed.repetitions == 2

    def test_review_item_easy(self):
        """Test reviewing item with quality 5 (easy)."""
        item = self.scheduler.add_item("user1", "math", "algebra", "quadratics", "Q", "A")

        reviewed = self.scheduler.review_item(item, quality=5)

        # Ease factor should increase
        assert reviewed.ease_factor > 2.5

    def test_review_item_hard(self):
        """Test reviewing item with quality 3 (hard)."""
        item = self.scheduler.add_item("user1", "math", "algebra", "quadratics", "Q", "A")

        reviewed = self.scheduler.review_item(item, quality=3)

        # Ease factor should decrease slightly
        assert reviewed.ease_factor < 2.5

    def test_start_session(self):
        """Test starting a review session."""
        # Add multiple items
        for i in range(5):
            self.scheduler.add_item("user1", "math", f"topic{i}", "sub", f"Q{i}", "A{i}")

        session = self.scheduler.start_session("user1", max_items=10)

        assert isinstance(session, ReviewSession)
        assert session.user_id == "user1"
        assert len(session.items) == 5

    def test_complete_session(self):
        """Test completing a review session."""
        for i in range(3):
            self.scheduler.add_item("user1", "math", f"topic{i}", "sub", f"Q{i}", "A{i}")

        session = self.scheduler.start_session("user1", max_items=10)

        results = [
            {"item_id": session.items[0].id, "quality": 5, "response_time": 2.5},
            {"item_id": session.items[1].id, "quality": 3, "response_time": 5.0},
            {"item_id": session.items[2].id, "quality": 4, "response_time": 3.0},
        ]

        result = self.scheduler.complete_session(session, results)

        assert "session_duration" in result
        assert result["items_reviewed"] == 3
        assert 0 <= result["average_quality"] <= 5

    def test_get_stats(self):
        """Test getting scheduler statistics."""
        self.scheduler.add_item("user1", "math", "topic1", "sub", "Q1", "A1")
        self.scheduler.add_item("user1", "math", "topic2", "sub", "Q2", "A2")

        stats = self.scheduler.get_stats("user1")

        assert "total_items" in stats
        assert "due_now" in stats
        assert "average_ease_factor" in stats
        assert "intervals" in stats
        assert stats["total_items"] >= 2

    def test_add_items_from_quiz(self):
        """Test adding items from quiz results."""
        quiz_results = {
            "subject": "mathematics",
            "topic": "calculus",
            "results": [
                {"question_id": "q1", "correct": False, "correct_answer": "4"},
                {"question_id": "q2", "correct": True, "correct_answer": "9x²-2"},
                {"question_id": "q3", "correct": False, "correct_answer": "x²+3x+C"},
            ]
        }

        items = self.scheduler.add_items_from_quiz("user1", quiz_results)

        # Should only add items for incorrect answers
        assert len(items) == 2
        assert all(item.user_id == "user1" for item in items)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])