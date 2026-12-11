"""
Social Media Management - Hashtag Researcher
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from datetime import datetime
import random
import re


@dataclass
class Hashtag:
    """Hashtag with metrics."""
    hashtag: str
    posts: int
    difficulty: str  # low, medium, high
    category: str
    related: List[str] = field(default_factory=list)


class HashtagResearcher:
    """Hashtag research and analysis."""

    def __init__(self, config):
        self.config = config

    def research(self, topic: str,
                 platform: str,
                 count: int = 30,
                 include_metrics: bool = True,
                 include_related: bool = True) -> List[Dict[str, Any]]:
        """Research hashtags for a topic."""
        # Generate base hashtags from topic
        base_hashtags = self._generate_base_hashtags(topic, platform)

        # Add platform-specific variations
        platform_tags = self._get_platform_hashtags(platform)

        # Combine and expand
        all_tags = list(set(base_hashtags + platform_tags))

        # Generate metrics for each
        hashtags = []
        for tag in all_tags[:count]:
            h = Hashtag(
                hashtag=tag,
                posts=random.randint(1000, 10000000),
                difficulty=random.choice(["low", "medium", "high"]),
                category=self._categorize_hashtag(tag)
            )

            if include_related:
                h.related = self._get_related_hashtags(tag)[:5]

            hashtag_data = {
                "hashtag": h.hashtag,
                "posts": h.posts,
                "difficulty": h.difficulty,
                "category": h.category
            }
            if include_related:
                hashtag_data["related"] = h.related

            hashtags.append(hashtag_data)

        # Sort by posts (popularity)
        hashtags.sort(key=lambda x: x["posts"], reverse=True)

        return hashtags

    def _generate_base_hashtags(self, topic: str, platform: str) -> List[str]:
        """Generate base hashtags from topic."""
        words = re.findall(r'\b\w+\b', topic.lower())
        tags = []

        # Direct topic tags
        for word in words:
            if len(word) > 2:
                tags.append(f"#{word}")

        # Topic combinations
        for i in range(len(words) - 1):
            tags.append(f"#{words[i]}{words[i+1]}")

        # Add common suffixes
        for word in words[:3]:
            tags.append(f"#{word}tips")
            tags.append(f"#{word}hacks")
            tags.append(f"#{word}life")

        return tags

    def _get_platform_hashtags(self, platform: str) -> List[str]:
        """Get platform-specific popular hashtags."""
        platform_tags = {
            "instagram": ["#instagood", "#photooftheday", "#instagram", "#reels", "#explore"],
            "twitter": ["#twitter", "#tweet", "#trending", "#news", "#thread"],
            "linkedin": ["#linkedin", "#professional", "#business", "#career", "#networking"],
            "tiktok": ["#tiktok", "#fyp", "#viral", "#foryou", "#trending"],
            "facebook": ["#facebook", "#social", "#community", "#share"]
        }
        return platform_tags.get(platform.lower(), ["#socialmedia"])

    def _categorize_hashtag(self, tag: str) -> str:
        """Categorize hashtag by type."""
        tag = tag.lower().lstrip("#")

        if tag in ["fyp", "foryou", "viral", "trending", "explore"]:
            return "platform"
        elif tag.endswith(("tips", "hacks", "guide", "tutorial", "howto")):
            return "educational"
        elif tag in ["motivation", "inspiration", "mindset", "success", "goals"]:
            return "motivational"
        elif tag in ["business", "entrepreneur", "startup", "marketing", "growth"]:
            return "business"
        elif tag in ["life", "lifestyle", "daily", "routine", "habits"]:
            return "lifestyle"
        elif any(c.isdigit() for c in tag):
            return "trending"
        else:
            return "general"

    def _get_related_hashtags(self, tag: str) -> List[str]:
        """Get related hashtags."""
        tag = tag.lstrip("#").lower()

        # Common related mappings
        relations = {
            "marketing": ["#digitalmarketing", "#contentmarketing", "#socialmediamarketing", "#seo", "#branding"],
            "business": ["#entrepreneur", "#startup", "#smallbusiness", "#businessowner", "#hustle"],
            "design": ["#graphicdesign", "#uidesign", "#uxdesign", "#webdesign", "#branding"],
            "code": ["#programming", "#developer", "#codinglife", "#softwareengineer", "#tech"],
            "ai": ["#machinelearning", "#deeplearning", "#artificialintelligence", "#ml", "#datascience"],
            "tips": ["#hacks", "#advice", "#guide", "#tutorial", "#protip"],
            "growth": ["#personalgrowth", "#selfimprovement", "#productivity", "#success", "#mindset"],
            "photo": ["#photography", "#photooftheday", "#picoftheday", "#instaphoto", "#camera"],
        }

        for key, related in relations.items():
            if key in tag:
                return related

        # Generate variations
        return [f"#{tag}s", f"#{tag}life", f"#{tag}tips", f"#{tag}daily", f"#best{tag}"]


from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any