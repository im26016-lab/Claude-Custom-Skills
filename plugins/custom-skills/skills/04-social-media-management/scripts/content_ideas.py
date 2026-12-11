"""
Social Media Management - Content Ideation Engine
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from datetime import datetime
import random


@dataclass
class ContentIdea:
    """Content idea with metadata."""
    text: str
    platforms: List[str]
    hashtags: List[str]
    optimal_time: str
    content_type: str  # educational, promotional, engagement, behind-scenes
    theme: str


class ContentIdeationEngine:
    """Generate content ideas for social media."""

    def __init__(self, config):
        self.config = config

    def generate(self, niche: str,
                 count: int = 10,
                 platforms: List[str] = None,
                 include_hashtags: bool = True,
                 include_optimal_times: bool = True) -> List[Dict[str, Any]]:
        """Generate content ideas for a niche."""
        platforms = platforms or ["instagram", "twitter", "linkedin", "facebook"]

        # Content templates by type
        templates = {
            "educational": [
                "3 things I wish I knew about {niche} when I started",
                "The ultimate guide to {niche} for beginners",
                "Why {niche} matters more than you think",
                "Common myths about {niche} debunked",
                "How to master {niche} in 30 days",
                "5 {niche} mistakes that cost you time/money",
                "The science behind {niche} success",
                "{niche} vs {niche_alt}: Which is right for you?"
            ],
            "promotional": [
                "Exciting news: Our new {niche} feature is live!",
                "Behind the scenes: Building our {niche} solution",
                "Customer spotlight: How [Client] transformed their {niche}",
                "Limited time: Get {discount}% off our {niche} toolkit",
                "Join 10,000+ professionals using our {niche} platform"
            ],
            "engagement": [
                "What's your biggest {niche} challenge? Comment below 👇",
                "Poll: Which {niche} tool do you prefer? A) [Option 1] B) [Option 2]",
                "Fill in the blank: My {niche} workflow would be perfect if _____",
                "Tag someone who needs to see this {niche} tip!",
                "Unpopular opinion: {controversial_niche_opinion}"
            ],
            "behind-scenes": [
                "A day in the life of a {niche} expert",
                "How we built our {niche} workflow from scratch",
                "The tools we use for {niche} (and why)",
                "Mistakes we made in {niche} and what we learned",
                "Our {niche} setup: Hardware, software, and habits"
            ],
            "motivational": [
                "Started {niche} with zero experience. Now I'm here to help you.",
                "The {niche} journey: From beginner to expert",
                "Why consistency beats perfection in {niche}",
                "One {niche} habit that changed everything for me",
                "If you're struggling with {niche}, read this"
            ]
        }

        ideas = []
        content_types = list(templates.keys())

        for i in range(count):
            content_type = random.choice(content_types)
            template = random.choice(templates[content_type])

            # Fill template
            niche_alt = self._get_niche_alternative(niche)
            controversial = self._get_controversial_opinion(niche)

            text = template.format(
                niche=niche,
                niche_alt=niche_alt,
                discount=random.randint(20, 50),
                controversial_niche_opinion=controversial
            )

            # Select 2-3 platforms
            selected_platforms = random.sample(platforms, min(3, len(platforms)))

            # Generate hashtags
            hashtags = self._generate_hashtags(niche, selected_platforms) if include_hashtags else []

            # Optimal time
            optimal_time = self._get_optimal_time(selected_platforms) if include_optimal_times else "12:00"

            idea = ContentIdea(
                text=text,
                platforms=selected_platforms,
                hashtags=hashtags,
                optimal_time=optimal_time,
                content_type=content_type,
                theme=niche
            )

            ideas.append({
                "text": idea.text,
                "platforms": idea.platforms,
                "hashtags": idea.hashtags,
                "optimal_time": idea.optimal_time,
                "content_type": idea.content_type,
                "theme": idea.theme
            })

        return ideas

    def _get_niche_alternative(self, niche: str) -> str:
        """Get alternative niche for comparison."""
        alternatives = {
            "artificial intelligence": "traditional automation",
            "machine learning": "rule-based systems",
            "digital marketing": "traditional marketing",
            "remote work": "office work",
            "productivity": "busy work",
            "personal finance": "living paycheck to paycheck",
            "fitness": "sedentary lifestyle",
            "mental health": "ignoring stress",
            "programming": "no-code tools",
            "design": "template-based design"
        }
        return alternatives.get(niche.lower(), "the old way")

    def _get_controversial_opinion(self, niche: str) -> str:
        """Get controversial opinion for niche."""
        opinions = {
            "artificial intelligence": "AI will replace 50% of knowledge work in 5 years",
            "machine learning": "You don't need a PhD to do ML anymore",
            "digital marketing": "Email marketing is dead",
            "remote work": "Office culture is a productivity killer",
            "productivity": "Most productivity advice is just procrastination in disguise",
            "personal finance": "Budgeting is overrated; focus on earning more",
            "fitness": "Cardio is overrated for fat loss",
            "mental health": "Therapy isn't for everyone",
            "programming": "Code quality matters less than shipping",
            "design": "Good design is invisible; bad design is everywhere"
        }
        return opinions.get(niche.lower(), f"Traditional {niche} approaches are fundamentally flawed")

    def _generate_hashtags(self, niche: str, platforms: List[str]) -> List[str]:
        """Generate hashtags for niche and platforms."""
        niche_tags = [f"#{niche.replace(' ', '')}", f"#{niche.replace(' ', '_')}", f"#{niche}life"]
        platform_tags = []

        for p in platforms:
            if p == "instagram":
                platform_tags.extend(["#instagood", "#reels", "#explore"])
            elif p == "twitter":
                platform_tags.extend(["#twitter", "#thread"])
            elif p == "linkedin":
                platform_tags.extend(["#linkedin", "#professional"])
            elif p == "tiktok":
                platform_tags.extend(["#tiktok", "#fyp", "#viral"])

        return niche_tags + platform_tags[:10]

    def _get_optimal_time(self, platforms: List[str]) -> str:
        """Get optimal posting time for platforms."""
        optimal = {
            "instagram": "09:00",
            "twitter": "08:00",
            "linkedin": "09:00",
            "facebook": "09:00",
            "tiktok": "10:00"
        }
        # Return earliest optimal time among selected platforms
        times = [optimal.get(p, "12:00") for p in platforms]
        return min(times)


from dataclasses import dataclass
from typing import Dict, List, Optional, Any
import random