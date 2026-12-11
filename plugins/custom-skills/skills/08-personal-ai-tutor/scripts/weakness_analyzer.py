"""
Personal AI Tutor - Weakness Analyzer
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from collections import defaultdict
import statistics


@dataclass
class KnowledgeGap:
    """Identified knowledge gap."""
    subject: str
    topic: str
    subtopic: str
    severity: float  # 0.0 to 1.0
    evidence: List[str]
    recommended_actions: List[str]


@dataclass
class Misconception:
    """Detected misconception."""
    subject: str
    topic: str
    description: str
    frequency: int
    confidence: float
    correct_concept: str


class WeaknessAnalyzer:
    """Analyze learning weaknesses and knowledge gaps."""

    def __init__(self, progress_db_path: str = "data/progress.db"):
        self.progress_db_path = progress_db_path
        self.performance_history: Dict[str, List[Dict]] = defaultdict(list)

    def record_performance(self, user_id: str, subject: str, topic: str,
                           subtopic: str, score: float, time_spent: int,
                           question_type: str, bloom_level: str):
        """Record a performance data point."""
        key = f"{user_id}:{subject}:{topic}"
        self.performance_history[key].append({
            "topic": topic,
            "subtopic": subtopic,
            "score": score,
            "time_spent": time_spent,
            "question_type": question_type,
            "bloom_level": question_type,
            "timestamp": "now"  # Would use actual timestamp
        })

    def identify_gaps(self, user_id: str, subject: str, topic: str = None) -> List[KnowledgeGap]:
        """Identify knowledge gaps for a user."""
        gaps = []

        # Collect all relevant performance data
        if topic:
            keys = [f"{user_id}:{subject}:{topic}"]
        else:
            # Find all keys for this user and subject
            keys = [k for k in self.performance_history.keys()
                    if k.startswith(f"{user_id}:{subject}:")]

        # Analyze each topic
        for key in keys:
            data = self.performance_history[key]
            if not data:
                continue

            # Group by subtopic
            subtopic_scores = defaultdict(list)
            for entry in data:
                subtopic_scores[entry["subtopic"]].append(entry["score"])

            for subtopic, scores in subtopic_scores.items():
                avg_score = statistics.mean(scores) if scores else 0
                consistency = 1.0 - (statistics.stdev(scores) / max(statistics.mean(scores), 0.01)) if len(scores) > 1 else 0.5
                severity = max(0, 1.0 - avg_score) * (1.0 + (1.0 - consistency))

                if severity > 0.3:  # Threshold for identifying gap
                    gap = KnowledgeGap(
                        subject=subject,
                        topic=topic or "general",
                        subtopic=subtopic,
                        severity=min(1.0, severity),
                        evidence=[
                            f"Average score: {statistics.mean(scores):.2%}",
                            f"Attempts: {len(scores)}",
                            f"Consistency: {consistency:.2%}"
                        ],
                        recommended_actions=self._generate_gap_actions(subject, subtopic, severity)
                    )
                    gaps.append(gap)

        # Sort by severity
        gaps.sort(key=lambda g: g.severity, reverse=True)
        return gaps

    def detect_misconceptions(self, user_id: str, subject: str,
                              answers: List[Dict[str, Any]]) -> List[Misconception]:
        """Detect misconceptions from answer patterns."""
        misconceptions = []

        # Group incorrect answers by topic
        incorrect_by_topic = defaultdict(list)
        for answer in answers:
            if not answer.get("correct", False):
                topic = answer.get("topic", "unknown")
                incorrect_by_topic[topic].append(answer)

        # Common misconception patterns
        misconception_patterns = {
            "calculus": {
                "limits": [
                    ("confusing limit value with function value",
                     "limit(x→a) f(x) does not necessarily equal f(a)"),
                    ("thinking infinite limits don't exist",
                     "infinite limits are valid and describe unbounded behavior")
                ],
                "derivatives": [
                    ("confusing derivative with function value",
                     "derivative is rate of change, not the function value"),
                    ("misapplying chain rule",
                     "chain rule: d/dx[f(g(x))] = f'(g(x)) * g'(x)"),
                    ("thinking derivative of constant is 1",
                     "derivative of any constant is 0")
                ],
                "integrals": [
                    ("forgetting +C in indefinite integrals",
                     "indefinite integrals always include an arbitrary constant"),
                    ("confusing definite and indefinite integrals",
                     "definite integrals give a number; indefinite give a function family")
                ]
            },
            "algebra": {
                "quadratics": [
                    ("forgetting ± in quadratic formula",
                     "quadratic formula always has ± for two solutions"),
                    ("incorrectly factoring quadratics",
                     "check factoring by expanding (FOIL method)")
                ]
            },
            "physics": {
                "mechanics": [
                    ("confusing velocity and acceleration",
                     "velocity is rate of position change; acceleration is rate of velocity change"),
                    ("thinking heavier objects fall faster",
                     "in vacuum, all objects fall at same rate regardless of mass")
                ]
            }
        }

        for topic, answers_list in incorrect_by_topic.items():
            if subject in misconception_patterns and topic in misconception_patterns[subject]:
                for desc, correct in misconception_patterns[subject][topic]:
                    # Check if this misconception fits the wrong answers
                    if len(answers_list) >= 2:  # At least 2 wrong answers on same topic
                        misconception = Misconception(
                            subject=subject,
                            topic=topic,
                            description=desc,
                            frequency=len(answers_list),
                            confidence=min(0.9, len(answers_list) * 0.3),
                            correct_concept=correct
                        )
                        misconceptions.append(misconception)

        return misconceptions

    def analyze_retention(self, user_id: str, subject: str,
                          topic: str) -> Dict[str, Any]:
        """Analyze retention decay over time."""
        key = f"{user_id}:{subject}:{topic}"
        data = self.performance_history.get(key, [])

        if not data:
            return {"error": "No data available"}

        # Group by time periods (would use actual timestamps)
        # For now, simulate with score trend
        scores = [d["score"] for d in data]
        if len(scores) < 2:
            return {"error": "Insufficient data for retention analysis"}

        # Calculate trend
        trend = (scores[-1] - scores[0]) / len(scores) if len(scores) > 1 else 0

        return {
            "topic": topic,
            "total_attempts": len(scores),
            "initial_score": scores[0],
            "latest_score": scores[-1],
            "trend": "improving" if trend > 0.05 else "declining" if trend < -0.05 else "stable",
            "retention_risk": "high" if scores[-1] < 0.6 else "low",
            "recommended_review": "immediate" if scores[-1] < 0.5 else "soon" if scores[-1] < 0.7 else "normal"
        }

    def get_recommendations(self, gaps: List) -> List[str]:
        """Get recommendations based on identified gaps."""
        recommendations = []

        # Group by topic
        by_topic = defaultdict(list)
        for gap in gaps:
            by_topic[gap.topic].append(gap)

        for topic, topic_gaps in by_topic.items():
            total_severity = sum(g.severity for g in topic_gaps)
            avg_severity = total_severity / len(topic_gaps)

            if avg_severity > 0.7:
                recommendations.append(f"URGENT: Review {topic} fundamentals - multiple critical gaps detected")
            elif avg_severity > 0.5:
                recommendations.append(f"Schedule focused review of {topic} - significant gaps present")
            else:
                recommendations.append(f"Review {topic} subtopics: {', '.join(g.subtopic for g in topic_gaps)}")

        return recommendations

    def _generate_gap_actions(self, subject: str, subtopic: str, severity: float) -> List[str]:
        """Generate recommended actions for a knowledge gap."""
        actions = []

        if severity > 0.8:
            actions.append(f"Immediate review of {subtopic} fundamentals")
            actions.append(f"Complete practice problems for {subtopic}")
            actions.append(f"Watch tutorial videos on {subtopic}")
        elif severity > 0.5:
            actions.append(f"Review {subtopic} concepts")
            actions.append(f"Practice {subtopic} problems")
        else:
            actions.append(f"Brief review of {subtopic}")
            actions.append(f"Add {subtopic} to spaced repetition queue")

        # Subject-specific actions
        if subject == "calculus":
            if "limit" in subtopic:
                actions.append("Practice epsilon-delta proofs")
            elif "derivative" in subtopic:
                actions.append("Memorize derivative rules and chain rule")
            elif "integral" in subtopic:
                actions.append("Practice integration techniques: substitution, parts, partial fractions")
        elif subject == "algebra":
            if "quadratic" in subtopic:
                actions.append("Practice factoring and quadratic formula")
        elif subject == "physics":
            if "mechanics" in subtopic:
                actions.append("Draw free-body diagrams for practice problems")

        return actions[:3]  # Limit to 3 actions