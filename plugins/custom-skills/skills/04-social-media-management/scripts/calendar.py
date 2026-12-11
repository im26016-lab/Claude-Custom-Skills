"""
Social Media Management - Content Calendar
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import random


@dataclass
class Post:
    """Social media post."""
    id: str
    platform: str
    content: str
    hashtags: List[str] = field(default_factory=list)
    scheduled_time: Optional[datetime] = None
    media_urls: List[str] = field(default_factory=list)
    status: str = "draft"  # draft, scheduled, published, failed
    theme: Optional[str] = None


@dataclass
class WeekSchedule:
    """Weekly posting schedule."""
    week_number: int
    start_date: datetime
    end_date: datetime
    theme: str
    posts: List[Post] = field(default_factory=list)


class ContentCalendar:
    """Content calendar generator."""

    def __init__(self, config):
        self.config = config

    def create(self, month: str, platforms: List[str] = None,
               posts_per_week: int = 3,
               themes: List[Dict] = None) -> Dict[str, Any]:
        """Create a content calendar for the month."""
        # Parse month
        try:
            month_date = datetime.strptime(month, "%B %Y")
        except ValueError:
            try:
                month_date = datetime.strptime(month, "%Y-%m")
            except ValueError:
                month_date = datetime.now().replace(day=1)

        # Get month boundaries
        start_date = month_date.replace(day=1)
        if month_date.month == 12:
            end_date = month_date.replace(year=month_date.year + 1, month=1, day=1) - timedelta(days=1)
        else:
            end_date = month_date.replace(month=month_date.month + 1, day=1) - timedelta(days=1)

        # Calculate weeks
        weeks = self._calculate_weeks(start_date, end_date)

        platforms = platforms or ["instagram", "twitter", "linkedin"]

        # Default themes if not provided
        if not themes:
            themes = [
                {"week": 1, "theme": "product-showcase", "focus": "highlight new features"},
                {"week": 2, "theme": "behind-scenes", "focus": "team and process"},
                {"week": 3, "theme": "customer-stories", "focus": "share user success"},
                {"week": 4, "theme": "weekly-recap", "focus": "summarize achievements"}
            ]

        # Generate posts for each week
        weekly_schedule = {}
        for week in weeks:
            week_num = week.week_number
            theme_info = next((t for t in themes if t.get("week") == week_num), {})
            theme = theme_info.get("theme", "general")
            focus = theme_info.get("focus", "")

            posts = []
            for platform in platforms:
                for i in range(min(posts_per_week, 3)):  # Max 3 posts per platform per week
                    post = Post(
                        id=f"{platform}_{week_num}_{i}",
                        platform=platform,
                        content=f"[Week {week_num} - {theme}] Content about {focus}",
                        hashtags=self._generate_hashtags(platform, theme),
                        theme=theme,
                        scheduled_time=self._get_optimal_time(platform, week_num, i)
                    )
                    posts.append(post)

            weekly_schedule[f"week_{week_num}"] = {
                "theme": theme,
                "focus": focus,
                "start_date": week.start_date.isoformat(),
                "end_date": week.end_date.isoformat(),
                "posts": [
                    {
                        "id": p.id,
                        "platform": p.platform,
                        "content": p.content,
                        "hashtags": p.hashtags,
                        "scheduled_time": p.scheduled_time.isoformat() if p.scheduled_time else None,
                        "theme": p.theme
                    }
                    for p in posts
                ]
            }

        return {
            "month": month_date.strftime("%B %Y"),
            "year": month_date.year,
            "month_num": month_date.month,
            "platforms": platforms,
            "posts_per_week": posts_per_week,
            "total_posts": sum(len(w.get("posts", [])) for w in weekly_schedule.values()),
            "weekly_schedule": weekly_schedule
        }

    def _calculate_weeks(self, start_date: datetime, end_date: datetime) -> List:
        """Calculate weeks in month."""
        weeks = []
        current = start_date
        week_num = 1

        while current <= end_date:
            week_end = min(current + timedelta(days=6), end_date)
            weeks.append(type('Week', (), {
                'week_number': week_num,
                'start_date': current,
                'end_date': week_end
            })())
            current = week_end + timedelta(days=1)
            week_num += 1

        return weeks

    def _generate_hashtags(self, platform: str, theme: str) -> List[str]:
        """Generate hashtags for platform and theme."""
        base_tags = {
            "instagram": ["#instagood", "#photooftheday", "#instagram"],
            "twitter": ["#twitter", "#tweet"],
            "linkedin": ["#linkedin", "#professional"],
            "tiktok": ["#tiktok", "#viral", "#fyp"],
            "facebook": ["#facebook", "#social"]
        }

        theme_tags = {
            "product-showcase": ["#newproduct", "#launch", "#innovation"],
            "behind-scenes": ["#behindthescenes", "#team", "#process"],
            "customer-stories": ["#customersuccess", "#testimonial", "#casestudy"],
            "weekly-recap": ["#weeklyrecap", "#summary", "#achievements"],
            "educational": ["#learn", "#tips", "#education"],
            "motivational": ["#motivation", "#inspiration", "#mindset"]
        }

        tags = base_tags.get(platform, ["#socialmedia"])
        tags.extend(theme_tags.get(theme, ["#content"]))
        return tags[:15]  # Limit to 15 hashtags

    def _get_optimal_time(self, platform: str, week: int, post_index: int) -> datetime:
        """Get optimal posting time for platform."""
        optimal_times = {
            "instagram": ["09:00", "13:00", "18:00"],
            "facebook": ["09:00", "14:00", "19:00"],
            "twitter": ["08:00", "12:00", "17:00"],
            "linkedin": ["09:00", "13:00", "17:00"],
            "tiktok": ["10:00", "16:00", "21:00"]
        }

        times = optimal_times.get(platform, ["12:00"])
        time_str = times[post_index % len(times)]
        hour, minute = map(int, time_str.split(":"))

        # Base date (first day of month)
        base = datetime.now().replace(day=1, hour=hour, minute=minute, second=0, microsecond=0)
        return base + timedelta(weeks=week-1, days=post_index)