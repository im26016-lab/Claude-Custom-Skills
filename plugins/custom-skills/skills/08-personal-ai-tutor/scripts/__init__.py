"""
Personal AI Tutor - Main Package
"""

__version__ = "1.0.0"
__author__ = "JARVIS"

from .tutor_engine import TutorEngine
from .quiz_generator import QuizGenerator
from .weakness_analyzer import WeaknessAnalyzer
from .progress_tracker import ProgressTracker
from .learning_path import LearningPathGenerator
from .spaced_repetition import SpacedRepetitionScheduler

__all__ = [
    "TutorEngine",
    "QuizGenerator",
    "WeaknessAnalyzer",
    "ProgressTracker",
    "LearningPathGenerator",
    "SpacedRepetitionScheduler",
]