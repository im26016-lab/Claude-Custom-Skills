"""
Personal AI Tutor - Learning Path Generator
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Set
from datetime import datetime, timedelta
import json


@dataclass
class LearningNode:
    """Node in learning graph."""
    id: str
    subject: str
    topic: str
    subtopic: str
    level: str  # beginner, intermediate, advanced
    prerequisites: List[str] = field(default_factory=list)  # Node IDs
    estimated_time: int = 45  # minutes
    difficulty: float = 0.5  # 0.0 to 1.0
    resources: List[str] = field(default_factory=list)


@dataclass
class LearningMilestone:
    """Milestone in learning path."""
    id: str
    name: str
    description: str
    target_date: datetime
    required_nodes: List[str]  # Node IDs
    completed: bool = False
    completed_date: Optional[datetime] = None


@dataclass
class LearningPath:
    """Complete learning path."""
    id: str
    user_id: str
    goal: str
    subject: str
    start_date: datetime
    target_date: datetime
    nodes: List[LearningNode] = field(default_factory=list)
    milestones: List[LearningMilestone] = field(default_factory=list)
    total_estimated_hours: float = 0.0
    current_node_index: int = 0
    created_at: datetime = field(default_factory=datetime.now)


class LearningPathGenerator:
    """Generate personalized learning paths."""

    def __init__(self, knowledge_base: Dict[str, Any] = None):
        self.knowledge_base = knowledge_base or self._default_knowledge_base()
        self.subject_graphs = self._build_subject_graphs()

    def _default_knowledge_base(self) -> Dict[str, Any]:
        """Default knowledge base structure."""
        return {
            "mathematics": {
                "beginner": {
                    "algebra": ["basic_operations", "linear_equations", "inequalities"],
                    "geometry": ["basic_shapes", "area_perimeter", "angles"],
                    "arithmetic": ["fractions", "decimals", "percentages"]
                },
                "intermediate": {
                    "algebra": ["quadratics", "polynomials", "systems", "functions"],
                    "geometry": ["circles", "triangles", "coordinate_geometry"],
                    "trigonometry": ["unit_circle", "identities", "equations"],
                    "statistics": ["descriptive", "probability_basics", "distributions"]
                },
                "advanced": {
                    "calculus": ["limits", "derivatives", "integrals", "series", "multivariable"],
                    "linear_algebra": ["vectors", "matrices", "eigenvalues", "transformations"],
                    "statistics": ["inference", "regression", "bayesian", "experimental_design"]
                }
            },
            "physics": {
                "beginner": {
                    "mechanics": ["motion", "forces", "energy"],
                    "waves": ["sound", "light"]
                },
                "intermediate": {
                    "mechanics": ["kinematics", "dynamics", "momentum", "rotation"],
                    "electromagnetism": ["electric_fields", "magnetic_fields", "circuits"],
                    "thermodynamics": ["laws", "heat_engines", "entropy"]
                },
                "advanced": {
                    "quantum": ["wave_function", "schrodinger", "operators"],
                    "relativity": ["special", "general", "spacetime"],
                    "particle": ["standard_model", "feynman_diagrams"]
                }
            },
            "chemistry": {
                "beginner": {
                    "general": ["atoms", "periodic_table", "bonding", "states"],
                    "lab_safety": ["equipment", "procedures", "measurements"]
                },
                "intermediate": {
                    "organic": ["hydrocarbons", "functional_groups", "stereochemistry"],
                    "inorganic": ["coordination", "crystal_fields", "organometallic"],
                    "physical": ["thermo", "kinetics", "quantum_chem"]
                },
                "advanced": {
                    "organic": ["synthesis", "mechanisms", "spectroscopy", "total_synthesis"],
                    "physical": ["stat_mech", "quantum_chem", "surface_chem"]
                }
            }
        }

    def _build_subject_graphs(self) -> Dict[str, Dict[str, LearningNode]]:
        """Build prerequisite graphs for each subject."""
        graphs = {}

        for subject, levels in self.knowledge_base.items():
            graphs[subject] = {}
            node_id = 0

            for level, topics in levels.items():
                for topic, subtopics in topics.items():
                    for subtopic in subtopics:
                        # Determine prerequisites based on level order
                        prereqs = []
                        if level == "intermediate":
                            # Need beginner topics
                            for bt, bsubs in self.knowledge_base[subject].get("beginner", {}).items():
                                for bs in bsubs:
                                    prereqs.append(f"{subject}:beginner:{bt}:{bs}")
                        elif level == "advanced":
                            # Need intermediate topics
                            for it, isubs in self.knowledge_base[subject].get("intermediate", {}).items():
                                for isub in isubs:
                                    prereqs.append(f"{subject}:intermediate:{it}:{isub}")

                        node = LearningNode(
                            id=f"{subject}:{level}:{topic}:{subtopic}",
                            subject=subject,
                            topic=topic,
                            subtopic=subtopic,
                            level=level,
                            prerequisites=prereqs,
                            estimated_time=60 if level == "advanced" else 45,
                            difficulty={"beginner": 0.3, "intermediate": 0.6, "advanced": 0.9}[level]
                        )
                        graphs[subject][node.id] = node

        return graphs

    def create_path(self, user_id: str, goal: str,
                    timeline: str = "3 months",
                    hours_per_week: int = 10,
                    current_level: str = "beginner") -> LearningPath:
        """Create a personalized learning path."""
        # Parse timeline
        weeks = self._parse_timeline(timeline)
        target_date = datetime.now() + timedelta(weeks=weeks)

        # Determine subject from goal
        subject = self._extract_subject(goal)

        # Get relevant nodes based on current level and goal
        nodes = self._select_nodes(subject, goal, current_level)

        # Topological sort based on prerequisites
        sorted_nodes = self._topological_sort(nodes)

        # Create milestones
        milestones = self._create_milestones(sorted_nodes, weeks)

        # Calculate total hours
        total_hours = sum(n.estimated_time for n in sorted_nodes) / 60

        path = LearningPath(
            id=f"path_{user_id}_{datetime.now().strftime('%Y%m%d')}",
            user_id=user_id,
            goal=goal,
            subject=subject,
            start_date=datetime.now(),
            target_date=datetime.now() + timedelta(weeks=weeks),
            nodes=sorted_nodes,
            milestones=milestones,
            total_estimated_hours=total_hours
        )

        return path

    def _parse_timeline(self, timeline: str) -> int:
        """Parse timeline string to weeks."""
        timeline = timeline.lower()
        if "week" in timeline:
            return int(timeline.split()[0])
        elif "month" in timeline:
            return int(timeline.split()[0]) * 4
        elif "year" in timeline:
            return int(timeline.split()[0]) * 52
        return 12  # Default 3 months

    def _extract_subject(self, goal: str) -> str:
        """Extract subject from goal."""
        goal_lower = goal.lower()
        subjects = ["mathematics", "physics", "chemistry", "biology",
                    "computer science", "programming", "statistics",
                    "machine learning", "data science", "economics"]

        for subject in subjects:
            if subject in goal_lower:
                return subject

        # Default based on keywords
        if any(kw in goal_lower for kw in ["math", "calculus", "algebra", "statistics"]):
            return "mathematics"
        elif any(kw in goal_lower for kw in ["physics", "mechanics", "quantum"]):
            return "physics"
        elif any(kw in goal_lower for kw in ["chemistry", "organic", "molecule"]):
            return "chemistry"
        elif any(kw in goal_lower for kw in ["program", "code", "software", "algorithm"]):
            return "computer science"

        return "mathematics"  # Default

    def _select_nodes(self, subject: str, goal: str,
                      current_level: str) -> List[LearningNode]:
        """Select relevant nodes for the learning path."""
        if subject not in self.subject_graphs:
            return []

        nodes = list(self.subject_graphs[subject].values())

        # Filter by level
        level_order = {"beginner": 0, "intermediate": 1, "advanced": 2}
        current_idx = level_order.get(current_level, 0)

        # Include current level and target level
        target_idx = 2  # Default to advanced

        # Determine target level from goal
        if "beginner" in goal.lower() or "basic" in goal.lower():
            target_idx = 0
        elif "intermediate" in goal.lower():
            target_idx = 1

        filtered = []
        for node in nodes:
            node_level_idx = level_order.get(node.level, 0)
            if current_idx <= node_level_idx <= target_idx:
                filtered.append(node)

        return filtered

    def _topological_sort(self, nodes: List[LearningNode]) -> List[LearningNode]:
        """Sort nodes topologically by prerequisites."""
        # Build adjacency list
        node_map = {n.id: n for n in nodes}
        in_degree = {n.id: 0 for n in nodes}
        adj = {n.id: [] for n in nodes}

        for n in nodes:
            for prereq in n.prerequisites:
                if prereq in node_map:
                    adj[prereq].append(n.id)
                    in_degree[n.id] += 1

        # Kahn's algorithm
        queue = [nid for nid, deg in in_degree.items() if deg == 0]
        result = []

        while queue:
            nid = queue.pop(0)
            result.append(node_map[nid])

            for neighbor in adj[nid]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        # Add any remaining nodes (cycles or disconnected)
        remaining = [n for n in nodes if n.id not in [r.id for r in result]]
        result.extend(remaining)

        return result

    def _create_milestones(self, nodes: List[LearningNode], weeks: int) -> List:
        """Create milestones along the path."""
        if not nodes:
            return []

        milestones = []
        nodes_per_milestone = max(1, len(nodes) // max(1, weeks // 2))

        for i in range(0, len(nodes), nodes_per_milestone):
            chunk = nodes[i:i + nodes_per_milestone]
            milestone = LearningMilestone(
                id=f"milestone_{i // nodes_per_milestone + 1}",
                name=f"Milestone {i // nodes_per_milestone + 1}",
                description=f"Complete {len(chunk)} topics: {', '.join(n.subtopic for n in chunk)}",
                target_date=datetime.now() + timedelta(weeks=(i // nodes_per_milestone + 1) * 2),
                required_nodes=[n.id for n in chunk]
            )
            milestones.append(milestone)

        return milestones

    def get_next_node(self, path: LearningPath,
                      completed_nodes: Set[str]) -> Optional[LearningNode]:
        """Get next recommended node."""
        for node in path.nodes:
            if node.id not in completed_nodes:
                # Check prerequisites
                if all(p in completed_nodes for p in node.prerequisites):
                    return node
        return None

    def update_progress(self, path: LearningPath, completed_node_id: str) -> LearningPath:
        """Update path progress."""
        if completed_node_id not in [n.id for n in path.nodes]:
            return path

        # Update current node index
        for i, node in enumerate(path.nodes):
            if node.id == completed_node_id:
                path.current_node_index = i + 1
                break

        # Check milestone completion
        for milestone in path.milestones:
            if not milestone.completed:
                if all(n in completed_node_id for n in milestone.required_nodes):
                    milestone.completed = True
                    milestone.completed_date = datetime.now()

        return path

    def estimate_completion(self, path: LearningPath,
                            hours_per_week: int) -> Dict[str, Any]:
        """Estimate completion time."""
        remaining_nodes = path.nodes[path.current_node_index:]
        remaining_hours = sum(n.estimated_time for n in remaining_nodes) / 60
        weeks_remaining = remaining_hours / hours_per_week if hours_per_week > 0 else 0

        return {
            "remaining_nodes": len(remaining_nodes),
            "remaining_hours": remaining_hours,
            "weeks_remaining": weeks_remaining,
            "estimated_completion": datetime.now() + timedelta(weeks=weeks_remaining),
            "on_track": weeks_remaining <= (path.target_date - datetime.now()).days / 7
        }


from typing import Optional