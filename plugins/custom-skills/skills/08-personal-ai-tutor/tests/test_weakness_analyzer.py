"""
Personal AI Tutor - Weakness Analyzer Tests
"""

import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.weakness_analyzer import WeaknessAnalyzer, KnowledgeGap, Misconception


class TestWeaknessAnalyzer:
    """Test WeaknessAnalyzer functionality."""

    def setup_method(self):
        """Set up test fixtures."""
        self.analyzer = WeaknessAnalyzer()

    def test_identify_gaps(self):
        """Test identifying knowledge gaps."""
        # Record some performance data
        self.analyzer.record_performance("user1", "mathematics", "calculus", "limits", 0.3, 30, "mcq", "remember")
        self.analyzer.record_performance("user1", "mathematics", "calculus", "limits", 0.4, 25, "mcq", "understand")
        self.analyzer.record_performance("user1", "mathematics", "calculus", "derivatives", 0.8, 20, "mcq", "apply")

        gaps = self.analyzer.identify_gaps("user1", "mathematics")

        # Should find gap in limits (low scores)
        assert len(gaps) > 0
        gap_topics = [g.subtopic for g in gaps]
        assert "limits" in gap_topics

    def test_identify_gaps_no_gaps(self):
        """Test identifying gaps when performance is good."""
        self.analyzer.record_performance("user2", "mathematics", "calculus", "limits", 0.9, 15, "mcq", "remember")
        self.analyzer.record_performance("user2", "mathematics", "calculus", "derivatives", 0.85, 20, "mcq", "apply")

        gaps = self.analyzer.identify_gaps("user2", "mathematics")

        # Should have no significant gaps (or very low severity)
        high_severity_gaps = [g for g in gaps if g.severity > 0.5]
        assert len(high_severity_gaps) == 0

    def test_detect_misconceptions(self):
        """Test detecting misconceptions."""
        answers = [
            {"correct": False, "topic": "derivatives", "question_id": "q1"},
            {"correct": False, "topic": "derivatives", "question_id": "q2"},
            {"correct": True, "topic": "limits", "question_id": "q3"},
        ]

        misconceptions = self.analyzer.detect_misconceptions("user1", "calculus", answers)

        # Should detect misconceptions in derivatives (2 wrong answers)
        deriv_misconceptions = [m for m in misconceptions if m.topic == "derivatives"]
        assert len(deriv_misconceptions) > 0

    def test_analyze_retention(self):
        """Test retention analysis."""
        # Record multiple sessions with declining scores
        self.analyzer.record_performance("user1", "calculus", "limits", "basic", 0.9, 20, "mcq", "remember")
        self.analyzer.record_performance("user1", "calculus", "limits", "basic", 0.8, 25, "mcq", "understand")
        self.analyzer.record_performance("user1", "calculus", "limits", "basic", 0.6, 30, "mcq", "apply")
        self.analyzer.record_performance("user1", "calculus", "limits", "basic", 0.4, 35, "mcq", "apply")

        retention = self.analyzer.analyze_retention("user1", "calculus", "limits")

        assert retention["topic"] == "limits"
        assert retention["trend"] == "declining"
        assert retention["retention_risk"] == "high"

    def test_get_recommendations(self):
        """Test getting recommendations from gaps."""
        gap = type('obj', (object,), {
            'subject': 'calculus',
            'topic': 'limits',
            'subtopic': 'epsilon_delta',
            'severity': 0.8,
            'evidence': [],
            'recommended_actions': ['Review epsilon-delta', 'Practice problems']
        })()

        recommendations = self.analyzer.get_recommendations([gap])
        assert len(recommendations) > 0
        assert "limits" in recommendations[0]


class TestKnowledgeGap:
    """Test KnowledgeGap dataclass."""

    def test_knowledge_gap_creation(self):
        """Test knowledge gap creation."""
        gap = KnowledgeGap(
            subject="calculus",
            topic="limits",
            subtopic="epsilon_delta",
            severity=0.8,
            evidence=["Low score", "Inconsistent"],
            recommended_actions=["Review", "Practice"]
        )
        assert gap.subject == "calculus"
        assert gap.severity == 0.8


class TestMisconception:
    """Test Misconception dataclass."""

    def test_misconception_creation(self):
        """Test misconception creation."""
        m = Misconception(
            subject="calculus",
            topic="derivatives",
            description="Confusing derivative with function value",
            frequency=3,
            confidence=0.8,
            correct_concept="Derivative is rate of change"
        )
        assert m.subject == "calculus"
        assert m.confidence == 0.8


if __name__ == "__main__":
    pytest.main([__file__, "-v"])