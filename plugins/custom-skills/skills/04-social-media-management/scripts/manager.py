"""
Social Media Management - Main Manager Class
"""

from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import json

from .calendar import ContentCalendar
from .analytics import AnalyticsEngine
from .scheduler import PostScheduler
from .engagement import EngagementTracker
from .hashtags import HashtagResearcher
from .content_ideas import ContentIdeationEngine
from .team import TeamManager


@dataclass
class SocialMediaConfig:
    """Social media management configuration."""
    platforms: Dict[str, Dict] = None
    scheduling: Dict = None
    analytics: Dict = None
    content: Dict = None
    reporting: Dict = None

    def __post_init__(self):
        if self.platforms is None:
            self.platforms = {
                "instagram": {
                    "api_type": "instagram-basic-display",
                    "optimal_posting_times": ["09:00", "13:00", "18:00"],
                    "timezone": "UTC"
                },
                "facebook": {
                    "api_type": "facebook-graph",
                    "optimal_posting_times": ["09:00", "14:00", "19:00"],
                    "timezone": "UTC"
                },
                "twitter": {
                    "api_type": "twitter-v2",
                    "optimal_posting_times": ["08:00", "12:00", "17:00"],
                    "timezone": "UTC"
                },
                "linkedin": {
                    "api_type": "linkedin-api",
                    "optimal_posting_times": ["09:00", "13:00", "17:00"],
                    "timezone": "UTC"
                },
                "tiktok": {
                    "api_type": "tiktok-basic",
                    "optimal_posting_times": ["10:00", "16:00", "21:00"],
                    "timezone": "UTC"
                }
            }
        if self.scheduling is None:
            self.scheduling = {
                "auto_publish": False,
                "optimal_times_enabled": True,
                "time_buffer_minutes": 15,
                "max_retries": 3
            }
        if self.analytics is None:
            self.analytics = {
                "default_date_range": "last 30 days",
                "metrics": ["engagement", "reach", "impressions", "followers", "clicks"],
                "comparison_period": "previous 30 days"
            }
        if self.content is None:
            self.content = {
                "default_hashtags": "#marketing #business #growth",
                "max_hashtags": 30,
                "character_limits": {
                    "instagram": 2200,
                    "twitter": 280,
                    "linkedin": 3000,
                    "facebook": 2500
                }
            }
        if self.reporting is None:
            self.reporting = {
                "formats": ["pdf", "excel", "json"],
                "default_frequency": "monthly",
                "include_comparisons": True,
                "include_visualizations": True
            }


class SocialMediaManager:
    """Main social media management platform."""

    def __init__(self, config_path: Optional[str] = None):
        self.config = SocialMediaConfig()
        self.base_path = Path(__file__).parent.parent

        if config_path and Path(config_path).exists():
            with open(config_path) as f:
                config_data = json.load(f)
                for key, value in config_data.items():
                    if hasattr(self.config, key):
                        setattr(self.config, key, value)

        # Initialize sub-modules
        self.calendar = ContentCalendar(self.config)
        self.analytics = AnalyticsEngine(self.config)
        self.scheduler = PostScheduler(self.config)
        self.engagement = EngagementTracker(self.config)
        self.hashtags = HashtagResearcher(self.config)
        self.content_ideas = ContentIdeationEngine(self.config)
        self.team = TeamManager(self.config)

    def create_calendar(self, month: str, platforms: List[str] = None,
                        posts_per_week: int = 3,
                        themes: List[Dict] = None) -> Dict[str, Any]:
        """Create a content calendar for the month."""
        return self.calendar.create(
            month=month,
            platforms=platforms or ["instagram", "twitter", "linkedin"],
            posts_per_week=posts_per_week,
            themes=themes
        )

    def schedule_posts(self, calendar: Dict[str, Any],
                       auto_publish: bool = False,
                       optimal_times: bool = True) -> Dict[str, Any]:
        """Schedule posts from calendar."""
        return self.scheduler.schedule(
            calendar=calendar,
            auto_publish=auto_publish,
            optimal_times=optimal_times
        )

    def get_analytics(self, platform: str,
                      date_range: str = None,
                      metrics: List[str] = None,
                      comparison_period: str = None,
                      granularity: str = "day") -> Dict[str, Any]:
        """Get analytics for a platform."""
        return self.analytics.analyze(
            platform=platform,
            date_range=date_range or self.config.analytics["default_date_range"],
            metrics=metrics or self.config.analytics["metrics"],
            comparison_period=comparison_period or self.config.analytics["comparison_period"],
            granularity=granularity
        )

    def generate_report(self, report_type: str,
                        platforms: List[str] = None,
                        date_range: str = "last 90 days",
                        include_visualizations: bool = True,
                        output_path: str = None) -> Dict[str, Any]:
        """Generate analytics report."""
        return self.analytics.generate_report(
            report_type=report_type,
            platforms=platforms or list(self.config.platforms.keys()),
            date_range=date_range,
            include_visualizations=include_visualizations,
            output_path=output_path
        )

    def generate_content_ideas(self, niche: str,
                               count: int = 10,
                               platforms: List[str] = None,
                               include_hashtags: bool = True,
                               include_optimal_times: bool = True) -> List[Dict[str, Any]]:
        """Generate content ideas for a niche."""
        return self.content_ideas.generate(
            niche=niche,
            count=count,
            platforms=platforms or list(self.config.platforms.keys()),
            include_hashtags=include_hashtags,
            include_optimal_times=include_optimal_times
        )

    def research_hashtags(self, topic: str,
                          platform: str,
                          count: int = 30,
                          include_metrics: bool = True,
                          include_related: bool = True) -> List[Dict[str, Any]]:
        """Research hashtags for a topic."""
        return self.hashtags.research(
            topic=topic,
            platform=platform,
            count=count,
            include_metrics=include_metrics,
            include_related=include_related
        )

    def track_engagement(self, post_ids: List[str],
                         respond_to_comments: bool = True,
                         auto_reply: Dict = None) -> Dict[str, Any]:
        """Track and manage engagement."""
        return self.engagement.track(
            post_ids=post_ids,
            respond_to_comments=respond_to_comments,
            auto_reply=auto_reply
        )

    def invite_team_member(self, email: str,
                           role: str,
                           permissions: List[str]) -> Dict[str, Any]:
        """Invite a team member."""
        return self.team.invite(
            email=email,
            role=role,
            permissions=permissions
        )

    def list_team_members(self) -> Dict[str, Any]:
        """List team members."""
        return self.team.list_members()

    def assign_task(self, team_member_id: str,
                    task_type: str,
                    description: str,
                    due_date: str) -> Dict[str, Any]:
        """Assign task to team member."""
        return self.team.assign_task(
            team_member_id=team_member_id,
            task_type=task_type,
            description=description,
            due_date=due_date
        )

    def export_data(self, data: Any,
                    format: str = "json",
                    output_path: str = None) -> Dict[str, Any]:
        """Export data in various formats."""
        output = Path(output_path) if output_path else None

        if format == "json":
            if output:
                with open(output, "w") as f:
                    json.dump(data, f, indent=2)
        elif format == "excel":
            import pandas as pd
            df = pd.DataFrame(data if isinstance(data, list) else [data])
            if output:
                df.to_excel(output, index=False)
        elif format == "csv":
            import pandas as pd
            df = pd.DataFrame(data if isinstance(data, list) else [data])
            if output:
                df.to_csv(output, index=False)

        return {"exported": True, "format": format, "path": str(output) if output else None}


import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass