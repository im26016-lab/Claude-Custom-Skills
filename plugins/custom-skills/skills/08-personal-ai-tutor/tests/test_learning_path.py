"""
Personal AI Tutor - Learning Path Generator Tests
"""

import pytest
from pathlib import Path
import sys
from datetime import datetime, timedelta

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.learning_path import (
    LearningPathGenerator, LearningNode, LearningPath,
    LearningMilestone
)


class TestLearningPathGenerator:
    """Test LearningPathGenerator functionality."""

    def setup_method(self):
        """Set up test fixtures."""
        self.generator = LearningPathGenerator()

    def test_parse_timeline(self):
        """Test timeline parsing."""
        assert self.generator._parse_timeline("3 months") == 12
        assert self.generator._parse_timeline("6 weeks") == 6
        assert self.generator._parse_timeline("1 year") == 52
        assert self.generator._parse_timeline("invalid") == 12

    def test_extract_subject(self):
        """Test subject extraction from goal."""
        assert self.generator._extract_subject("master machine learning") == "mathematics"
        assert self.generator._extract_subject("learn physics mechanics") == "physics"
        assert self.generator._extract_subject("study organic chemistry") == "chemistry"
        assert self.generator._extract_subject("learn programming") == "computer science"

    def test_create_path(self):
        """Test creating a learning path."""
        path = self.generator.create_path(
            user_id="user1",
            goal="master calculus",
            timeline="3 months",
            hours_per_week=10,
            current_level="intermediate"
        )

        assert isinstance(path, LearningPath)
        assert path.user_id == "user1"
        assert path.goal == "master calculus"
        assert path.subject == "mathematics"
        assert len(path.nodes) > 0
        assert len(path.milestones) > 0
        assert path.total_estimated_hours > 0

    def test_select_nodes(self):
        """Test node selection by level."""
        nodes = self.generator._select_nodes("mathematics", "master calculus", "beginner")
        assert len(nodes) > 0

        # Should include beginner and intermediate nodes
        levels = set(n.level for n in nodes)
        assert "beginner" in levels or "intermediate" in levels

    def test_topological_sort(self):
        """Test topological sorting of nodes."""
        # Create test nodes with prerequisites
        node_a = LearningNode("A", "math", "topic1", "sub1", "beginner", [])
        node_b = LearningNode("B", "math", "topic2", "sub2", "intermediate", ["A"])
        node_c = LearningNode("C", "math", "topic3", "sub3", "advanced", ["B"])

        sorted_nodes = self.generator._topological_sort([node_c, node_a, node_b])

        # A should come before B, B before C
        ids = [n.id for n in sorted_nodes]
        assert ids.index("A") < ids.index("B")
        assert ids.index("B") < ids.index("C")

    def test_create_milestones(self):
        """Test milestone creation."""
        nodes = [
            LearningNode(f"N{i}", "math", f"topic{i}", f"sub{i}", "beginner", [])
            for i in range(10)
        ]

        milestones = self.generator._create_milestones(nodes, 12)

        assert len(milestones) > 0
        for m in milestones:
            assert isinstance(m, LearningMilestone)
            assert len(m.required_nodes) > 0

    def test_get_next_node(self):
        """Test getting next recommended node."""
        path = self.generator.create_path("user1", "master calculus", "3 months", 10, "beginner")

        # Initially, no nodes completed
        next_node = self.generator.get_next_node(path, set())
        assert next_node is not None

        # After completing first node
        first_node_id = path.nodes[0].id
        next_node = self.generator.get_next_node(path, {first_node_id})
        assert next_node is not None
        assert next_node.id != first_node_id

    def test_update_progress(self):
        """Test updating path progress."""
        path = self.generator.create_path("user1", "master calculus", "3 months", 10, "beginner")

        first_node_id = path.nodes[0].id
        updated_path = self.generator.update_progress(path, first_node_id)

        assert updated_path.current_node_index == 1

    def test_estimate_completion(self):
        """Test completion estimation."""
        path = self.generator.create_path("user1", "master calculus", "3 months", 10, "beginner")

        # Complete first few nodes
        for i in range(3):
            path.current_node_index = i

        estimate = self.generator.estimate_completion(path, 10)

        assert "remaining_nodes" in estimate
        assert "remaining_hours" in estimate
        assert "weeks_remaining" in estimate
        assert "estimated_completion" in estimate
        assert "on_track" in estimate


class TestLearningNode:
    """Test LearningNode dataclass."""

    def test_node_creation(self):
        """Test node creation."""
        node = LearningNode(
            id="test-001",
            subject="mathematics",
            topic="calculus",
            subtopic="limits",
            level="intermediate",
            prerequisites=["node-001"],
            estimated_time=60,
            difficulty=0.7
        )
        assert node.id == "test-001"
        assert node.subject == "mathematics"
        assert node.prerequisites == ["node-001"]


class TestLearningMilestone:
    """Test LearningMilestone dataclass."""

    def test_milestone_creation(self):
        """Test milestone creation."""
        from datetime import datetime
        milestone = LearningMilestone(
            id="ms-001",
            name="Milestone 1",
            description="Complete basics",
            target_date=datetime.now() + timedelta(weeks=2),
            required_nodes=["node1", "node2"]
        )
        assert milestone.name == "Milestone 1"
        assert len(milestone.required_nodes) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])