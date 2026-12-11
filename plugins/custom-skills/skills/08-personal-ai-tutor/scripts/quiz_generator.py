"""
Personal AI Tutor - Quiz Generator
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum
import random
import math


class QuestionType(Enum):
    MCQ = "multiple_choice"
    SHORT_ANSWER = "short_answer"
    TRUE_FALSE = "true_false"
    FILL_BLANK = "fill_blank"
    CODING = "coding"
    PROOF = "proof"


class BloomLevel(Enum):
    REMEMBER = 1
    UNDERSTAND = 2
    APPLY = 3
    ANALYZE = 4
    EVALUATE = 5
    CREATE = 6


@dataclass
class Question:
    """Quiz question."""
    id: str
    type: QuestionType
    bloom_level: BloomLevel
    question: str
    options: List[str] = field(default_factory=list)  # For MCQ
    answer: str = ""
    explanation: str = ""
    difficulty: float = 0.5  # 0.0 to 1.0
    topic: str = ""
    subtopic: str = ""


@dataclass
class Quiz:
    """Quiz structure."""
    id: str
    subject: str
    topic: str
    difficulty: str  # easy, medium, hard, adaptive
    questions: List[Question]
    time_limit: int  # minutes
    adaptive: bool = True
    passing_score: float = 0.7


class QuizGenerator:
    """Adaptive quiz generator using Bloom's taxonomy and IRT."""

    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.question_bank = self._initialize_question_bank()
        self.irt_params = {}  # Item Response Theory parameters

    def _initialize_question_bank(self) -> Dict[str, List[Question]]:
        """Initialize question bank by topic."""
        return {
            "calculus_limits": [
                Question("q1", QuestionType.MCQ, BloomLevel.REMEMBER,
                         "What is lim(x→2) (x²-4)/(x-2)?",
                         ["0", "4", "2", "undefined"], "4",
                         "Factor numerator: (x-2)(x+2)/(x-2) = x+2 → 4",
                         0.3, "calculus", "limits"),
                Question("q2", QuestionType.MCQ, BloomLevel.UNDERSTAND,
                         "If lim(x→a) f(x) = L and lim(x→a) g(x) = M, what is lim(x→a) [f(x)+g(x)]?",
                         ["L+M", "L-M", "L*M", "L/M"], "L+M",
                         "Limit of sum = sum of limits",
                         0.4, "calculus", "limits"),
                Question("q3", QuestionType.SHORT_ANSWER, BloomLevel.APPLY,
                         "Evaluate lim(x→0) sin(x)/x",
                         [], "1",
                         "Standard limit result using squeeze theorem",
                         0.5, "calculus", "limits"),
            ],
            "calculus_derivatives": [
                Question("q4", QuestionType.MCQ, BloomLevel.REMEMBER,
                         "What is the derivative of f(x) = xⁿ?",
                         ["nxⁿ⁻¹", "xⁿ⁺¹/(n+1)", "nxⁿ⁺¹", "xⁿ⁻¹"], "nxⁿ⁻¹",
                         "Power rule: d/dx[xⁿ] = nxⁿ⁻¹",
                         0.3, "calculus", "derivatives"),
                Question("q5", QuestionType.SHORT_ANSWER, BloomLevel.APPLY,
                         "Find f'(x) for f(x) = 3x³ - 2x + 5",
                         [], "9x² - 2",
                         "Apply power rule to each term",
                         0.4, "calculus", "derivatives"),
                Question("q6", QuestionType.MCQ, BloomLevel.ANALYZE,
                         "If f(x) = sin(x²), what is f'(x)?",
                         ["cos(x²)", "2x*cos(x²)", "2cos(x)", "x*cos(x²)"], "2x*cos(x²)",
                         "Chain rule: derivative of sin(u) = cos(u)*u'",
                         0.6, "calculus", "derivatives"),
            ],
            "calculus_integrals": [
                Question("q7", QuestionType.SHORT_ANSWER, BloomLevel.REMEMBER,
                         "What is ∫xⁿ dx?",
                         [], "xⁿ⁺¹/(n+1) + C (n≠-1)",
                         "Reverse power rule",
                         0.3, "calculus", "integrals"),
                Question("q8", QuestionType.SHORT_ANSWER, BloomLevel.APPLY,
                         "Evaluate ∫(2x+3)dx from 0 to 2",
                         [], "10",
                         "∫(2x+3)dx = x²+3x, evaluate from 0 to 2: (4+6)-(0+0)=10",
                         0.5, "calculus", "integrals"),
            ],
            "physics_mechanics": [
                Question("q9", QuestionType.MCQ, BloomLevel.REMEMBER,
                         "What is Newton's second law?",
                         ["F=ma", "E=mc²", "v=d/t", "p=mv"], "F=ma",
                         "Force = mass × acceleration",
                         0.2, "physics", "mechanics"),
                Question("q10", QuestionType.SHORT_ANSWER, BloomLevel.APPLY,
                         "A 5kg object accelerates at 3 m/s². What is the force?",
                         [], "15 N",
                         "F = ma = 5 × 3 = 15 N",
                         0.4, "physics", "mechanics"),
            ],
            "algebra_quadratics": [
                Question("q11", QuestionType.MCQ, BloomLevel.UNDERSTAND,
                         "What is the discriminant of ax²+bx+c=0?",
                         ["b²-4ac", "b²+4ac", "b-4ac", "4ac-b²"], "b²-4ac",
                         "Discriminant determines nature of roots",
                         0.3, "algebra", "quadratics"),
                Question("q12", QuestionType.SHORT_ANSWER, BloomLevel.APPLY,
                         "Solve x²-5x+6=0",
                         [], "x=2, x=3",
                         "Factor: (x-2)(x-3)=0",
                         0.4, "algebra", "quadratics"),
            ],
        }

    def create_quiz(self, subject: str, topic: str,
                    difficulty: str = "adaptive",
                    count: int = 10,
                    time_limit: int = 30) -> Quiz:
        """Create a quiz for a subject/topic."""
        topic_key = f"{subject}_{topic}"

        # Get relevant questions
        questions = self.question_bank.get(f"{subject}_{topic}", [])

        if not questions:
            # Generate from other topics in same subject
            for key, qs in self.question_bank.items():
                if key.startswith(f"{subject}_"):
                    questions.extend(qs)

        if not questions:
            # Fallback to any questions
            for qs in self.question_bank.values():
                questions.extend(qs)

        # Filter by difficulty if not adaptive
        if difficulty != "adaptive":
            diff_map = {"easy": 0.4, "medium": 0.6, "hard": 0.8}
            target = diff_map.get(difficulty, 0.5)
            questions = [q for q in questions if abs(q.difficulty - target) < 0.3]

        # Select questions
        if len(questions) > count:
            selected = random.sample(questions, count)
        else:
            selected = questions[:count]
            # Duplicate and vary if needed
            while len(selected) < count:
                for q in questions:
                    if len(selected) >= count:
                        break
                    # Create variation
                    var = Question(
                        id=f"{q.id}_var{len(selected)}",
                        type=q.type,
                        bloom_level=q.bloom_level,
                        question=q.question,
                        options=q.options[:],
                        answer=q.answer,
                        explanation=q.explanation,
                        difficulty=min(1.0, q.difficulty + random.uniform(-0.1, 0.1)),
                        topic=q.topic,
                        subtopic=q.subtopic
                    )
                    selected.append(var)

        return Quiz(
            id=f"quiz_{subject}_{topic}_{random.randint(1000,9999)}",
            subject=subject,
            topic=topic,
            difficulty=difficulty,
            questions=selected[:count],
            time_limit=time_limit,
            adaptive=difficulty == "adaptive"
        )

    def grade_quiz(self, quiz: Quiz, answers: Dict[str, str]) -> Dict[str, Any]:
        """Grade a quiz."""
        results = []
        correct = 0

        for question in quiz.questions:
            user_answer = answers.get(question.id, "")
            is_correct = self._check_answer(user_answer, question.answer)

            results.append({
                "question_id": question.id,
                "correct": is_correct,
                "user_answer": user_answer,
                "correct_answer": question.answer,
                "explanation": question.explanation
            })

            if is_correct:
                correct += 1

        score = correct / len(quiz.questions) if quiz.questions else 0
        passed = score >= quiz.passing_score

        return {
            "quiz_id": quiz.id,
            "score": score,
            "correct": correct,
            "total": len(quiz.questions),
            "passed": passed,
            "results": results,
            "feedback": self._generate_feedback(score, results)
        }

    def _check_answer(self, user_answer: str, correct_answer: str) -> bool:
        """Check if answer is correct."""
        user_norm = user_answer.strip().lower().replace(" ", "")
        correct_norm = correct_answer.strip().lower().replace(" ", "")
        return user_norm == correct_norm

    def _generate_feedback(self, score: float, results: List[Dict]) -> str:
        """Generate feedback based on score."""
        if score >= 0.9:
            return "Excellent! You have mastered this topic."
        elif score >= 0.7:
            return "Good job! Review the incorrect answers to strengthen your understanding."
        elif score >= 0.5:
            return "Fair effort. Focus on the areas where you made mistakes."
        else:
            return "Keep practicing! Review the lesson material and try again."

    def analyze_performance(self, quiz: Quiz, answers: Dict[str, str]) -> Dict[str, Any]:
        """Analyze quiz performance in detail."""
        grade_result = self.grade_quiz(quiz, answers)

        # Analyze by Bloom level
        bloom_analysis = {}
        for level in ["REMEMBER", "UNDERSTAND", "APPLY", "ANALYZE", "EVALUATE", "CREATE"]:
            level_questions = [r for r in grade_result["results"]
                             if any(q.id == r["question_id"] and q.bloom_level.name == level
                                  for q in quiz.questions)]
            if level_questions:
                correct = sum(1 for r in level_questions if r["correct"])
                bloom_analysis[level] = {
                    "total": len(level_questions),
                    "correct": correct,
                    "accuracy": correct / len(level_questions)
                }

        # Analyze by topic
        topic_analysis = {}
        for q in quiz.questions:
            if q.topic not in topic_analysis:
                topic_analysis[q.topic] = {"total": 0, "correct": 0}
            topic_analysis[q.topic]["total"] += 1
            for r in grade_result["results"]:
                if r["question_id"] == q.id and r["correct"]:
                    topic_analysis[q.topic]["correct"] += 1

        for topic, data in topic_analysis.items():
            data["accuracy"] = data["correct"] / data["total"] if data["total"] > 0 else 0

        # Identify weaknesses
        weaknesses = []
        for topic, data in topic_analysis.items():
            if data["accuracy"] < 0.6:
                weaknesses.append(f"Low accuracy in {topic}: {data['accuracy']:.1%}")

        for level, data in bloom_analysis.items():
            if data["accuracy"] < 0.6:
                weaknesses.append(f"Struggling with {level.lower()} level questions")

        return {
            "overall_score": grade_result["score"],
            "bloom_analysis": bloom_analysis,
            "topic_analysis": topic_analysis,
            "weaknesses": weaknesses,
            "recommendations": self._generate_recommendations(weaknesses)
        }

    def _generate_recommendations(self, weaknesses: List[str]) -> List[str]:
        """Generate study recommendations."""
        recs = []
        for w in weaknesses:
            if "Low accuracy" in w:
                topic = w.split("in ")[1].split(":")[0]
                recs.append(f"Review {topic} fundamentals and practice more problems")
            elif "Struggling with" in w:
                level = w.split("with ")[1].split(" ")[0]
                recs.append(f"Practice more {level.lower()} level questions to build higher-order thinking")
        return recs[:5]