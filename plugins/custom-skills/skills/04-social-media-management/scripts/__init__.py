"""
Social Media Management - Main Package
"""

__version__ = "1.0.0"
__author__ = "JARVIS"

from .manager import SocialMediaManager
from .calendar import ContentCalendar
from .analytics import AnalyticsEngine
from .scheduler import PostScheduler
from .engagement import EngagementTracker
from .hashtags import HashtagResearcher
from .content_ideas import ContentIdeationEngine
from .team import TeamManager

__all__ = [
    "SocialMediaManager",
    "ContentCalendar",
    "AnalyticsEngine",
    "PostScheduler",
    "EngagementTracker",
    "HashtagResearcher",
    "ContentIdeationEngine",
    "TeamManager",
]