"""
Social Media Management - Engagement Tracker
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from datetime import datetime
import random
import re


@dataclass
class Comment:
    """Social media comment."""
    id: str
    post_id: str
    author: str
    text: str
    timestamp: datetime
    sentiment: str = "neutral"  # positive, neutral, negative
    replied: bool = False
    reply_text: Optional[str] = None


class EngagementTracker:
    """Engagement tracking and management."""

    def __init__(self, config):
        self.config = config
        self.comments: List[Comment] = []

    def track(self, post_ids: List[str],
              respond_to_comments: bool = True,
              auto_reply: Dict = None) -> Dict[str, Any]:
        """Track engagement for posts."""
        tracked_comments = []

        for post_id in post_ids:
            # Fetch comments (mock implementation)
            post_comments = self._fetch_comments(post_id)

            for comment in post_comments:
                # Analyze sentiment
                sentiment = self._analyze_sentiment(comment.text)
                comment.sentiment = sentiment

                # Auto-reply if enabled
                if respond_to_comments and auto_reply and auto_reply.get("enabled"):
                    if self._should_reply(comment, auto_reply):
                        reply = self._generate_reply(comment, auto_reply)
                        self._post_reply(comment, reply)
                        comment.replied = True
                        comment.reply_text = reply

                self.comments.append(comment)
                tracked_comments.append(comment)

        # Analyze sentiment distribution
        sentiments = [c.sentiment for c in tracked_comments]
        sentiment_dist = {
            "positive": sentiments.count("positive"),
            "neutral": sentiments.count("neutral"),
            "negative": sentiments.count("negative")
        }

        return {
            "posts_analyzed": len(post_ids),
            "comments_analyzed": len(tracked_comments),
            "comments_responded": sum(1 for c in tracked_comments if c.replied),
            "engagement_rate": self._calculate_engagement_rate(post_ids, tracked_comments),
            "sentiment_distribution": sentiment_dist,
            "top_keywords": self._extract_keywords(tracked_comments)
        }

    def _fetch_comments(self, post_id: str) -> List[Comment]:
        """Fetch comments for a post (mock implementation)."""
        # In real implementation, would call platform APIs
        mock_comments = [
            Comment(id=f"c_{random.randint(1000,9999)}", post_id=post_id,
                   author="user123", text="Great content! Very helpful 👍",
                   timestamp=datetime.now(), sentiment="positive"),
            Comment(id=f"c_{random.randint(1000,9999)}", post_id=post_id,
                   author="user456", text="Thanks for sharing this!",
                   timestamp=datetime.now(), sentiment="positive"),
            Comment(id=f"c_{random.randint(1000,9999)}", post_id=post_id,
                   author="user789", text="Could you explain more about this?",
                   timestamp=datetime.now(), sentiment="neutral"),
        ]
        return mock_comments[:random.randint(1, 3)]

    def _analyze_sentiment(self, text: str) -> str:
        """Analyze sentiment of text (simplified)."""
        positive_words = ["great", "awesome", "love", "amazing", "great", "thank", "helpful", "good", "excellent", "fantastic"]
        negative_words = ["bad", "terrible", "hate", "awful", "worst", "useless", "waste", "disappointed"]

        text_lower = text.lower()
        pos_count = sum(1 for w in positive_words if w in text_lower)
        neg_count = sum(1 for w in negative_words if w in text_lower)

        if pos_count > neg_count:
            return "positive"
        elif neg_count > pos_count:
            return "negative"
        return "neutral"

    def _should_reply(self, comment: Comment, auto_reply: Dict) -> bool:
        """Determine if we should reply to comment."""
        keywords = auto_reply.get("keywords", ["question", "help", "thanks"])
        text_lower = comment.text.lower()
        return any(kw in text_lower for kw in keywords)

    def _generate_reply(self, comment: Comment, auto_reply: Dict) -> str:
        """Generate auto-reply."""
        template = auto_reply.get("template", "Thanks for the comment! 👍")
        return template.replace("{author}", comment.author)

    def _post_reply(self, comment: Comment, reply: str):
        """Post reply (mock - would call API in real implementation)."""
        pass

    def _calculate_engagement_rate(self, post_ids: List[str], comments: List[Comment]) -> float:
        """Calculate engagement rate."""
        total_comments = len(comments)
        # In real implementation, would fetch actual reach/impressions
        estimated_reach = len(post_ids) * 1000
        return round((total_comments / estimated_reach) * 100, 2) if estimated_reach > 0 else 0.0

    def _extract_keywords(self, comments: List[Comment]) -> List[Dict[str, int]]:
        """Extract common keywords from comments."""
        all_text = " ".join(c.text for c in comments)
        words = re.findall(r'\b\w{4,}\b', all_text.lower())
        freq = {}
        for word in words:
            if word not in ["this", "that", "with", "from", "have", "been", "were", "your", "would", "could"]:
                freq[word] = freq.get(word, 0) + 1
        return [{"keyword": k, "count": v} for k, v in sorted(freq.items(), key=lambda x: x[1], reverse=True)[:10]]