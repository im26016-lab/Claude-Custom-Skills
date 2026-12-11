"""
Social Media Management - Post Scheduler
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import random


@dataclass
class ScheduledPost:
    """Scheduled post."""
    id: str
    platform: str
    content: str
    hashtags: List[str]
    scheduled_time: datetime
    media_urls: List[str] = field(default_factory=list)
    status: str = "scheduled"  # scheduled, published, failed, cancelled
    retry_count: int = 0


class PostScheduler:
    """Post scheduling engine."""

    def __init__(self, config):
        self.config = config
        self.scheduled_posts: List[ScheduledPost] = []

    def schedule(self, calendar: Dict[str, Any],
                 auto_publish: bool = False,
                 optimal_times: bool = True) -> Dict[str, Any]:
        """Schedule posts from calendar."""
        scheduled = []

        weekly_schedule = calendar.get("weekly_schedule", {})
        for week_key, week_data in weekly_schedule.items():
            for post_data in week_data.get("posts", []):
                scheduled_time = datetime.fromisoformat(post_data["scheduled_time"]) if post_data.get("scheduled_time") else None

                if optimal_times and scheduled_time:
                    # Adjust to optimal time
                    optimal = self._get_optimal_time(post_data["platform"])
                    scheduled_time = scheduled_time.replace(hour=optimal["hour"], minute=optimal["minute"])

                post = ScheduledPost(
                    id=post_data["id"],
                    platform=post_data["platform"],
                    content=post_data["content"],
                    hashtags=post_data.get("hashtags", []),
                    scheduled_time=scheduled_time or datetime.now() + timedelta(days=1),
                    status="scheduled"
                )
                scheduled.append(post)
                self.scheduled_posts.append(post)

        return {
            "total_scheduled": len(scheduled),
            "posts": [
                {
                    "id": p.id,
                    "platform": p.platform,
                    "content": p.content[:100] + "..." if len(p.content) > 100 else p.content,
                    "hashtags": p.hashtags,
                    "scheduled_time": p.scheduled_time.isoformat() if p.scheduled_time else None,
                    "status": p.status
                }
                for p in scheduled
            ],
            "auto_publish": auto_publish,
            "next_post": min(p.scheduled_time for p in scheduled).isoformat() if scheduled else None
        }

    def _get_optimal_time(self, platform: str) -> Dict[str, int]:
        """Get optimal posting time for platform."""
        optimal_times = {
            "instagram": {"hour": 9, "minute": 0},
            "facebook": {"hour": 9, "minute": 0},
            "twitter": {"hour": 8, "minute": 0},
            "linkedin": {"hour": 9, "minute": 0},
            "tiktok": {"hour": 10, "minute": 0}
        }
        return optimal_times.get(platform, {"hour": 12, "minute": 0})

    def get_pending_posts(self) -> List[ScheduledPost]:
        """Get all pending scheduled posts."""
        return [p for p in self.scheduled_posts if p.status == "scheduled"]

    def get_posts_for_platform(self, platform: str) -> List[ScheduledPost]:
        """Get scheduled posts for a specific platform."""
        return [p for p in self.scheduled_posts if p.platform == platform and p.status == "scheduled"]

    def cancel_post(self, post_id: str) -> bool:
        """Cancel a scheduled post."""
        for post in self.scheduled_posts:
            if post.id == post_id:
                post.status = "cancelled"
                return True
        return False

    def reschedule_post(self, post_id: str, new_time: datetime) -> bool:
        """Reschedule a post."""
        for post in self.scheduled_posts:
            if post.id == post_id:
                post.scheduled_time = new_time
                return True
        return False

    def publish_post(self, post_id: str) -> bool:
        """Mark post as published (in real implementation, would call platform API)."""
        for post in self.scheduled_posts:
            if post.id == post_id:
                post.status = "published"
                return True
        return False


from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime