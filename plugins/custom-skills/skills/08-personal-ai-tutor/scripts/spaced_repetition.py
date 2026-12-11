"""
Personal AI Tutor - Spaced Repetition Scheduler (SM-2 Algorithm)
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import sqlite3
import os


@dataclass
class ReviewItem:
    """Item scheduled for review."""
    id: str
    user_id: str
    subject: str
    topic: str
    subtopic: str
    question: str
    answer: str
    interval_index: int = 0  # Index in interval sequence
    ease_factor: float = 2.5  # SM-2 ease factor
    repetitions: int = 0
    next_review: datetime = field(default_factory=datetime.now)
    last_review: Optional[datetime] = None
    quality: int = 0  # Last quality rating (0-5)


@dataclass
class ReviewSession:
    """A review session."""
    user_id: str
    items: List[ReviewItem]
    start_time: datetime
    end_time: Optional[datetime] = None
    results: List[Dict[str, Any]] = field(default_factory=list)


# SM-2 Algorithm intervals (in days)
SM2_INTERVALS = [1, 6, 14, 30, 60, 120, 240, 480, 960]


class SpacedRepetitionScheduler:
    """SM-2 based spaced repetition scheduler."""

    def __init__(self, db_path: str = "data/spaced_repetition.db"):
        self.db_path = db_path
        self._init_database()

    def _init_database(self):
        """Initialize SQLite database."""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS review_items (
                id TEXT PRIMARY KEY,
                user_id TEXT,
                subject TEXT,
                topic TEXT,
                subtopic TEXT,
                question TEXT,
                answer TEXT,
                interval_index INTEGER,
                ease_factor REAL,
                repetitions INTEGER,
                next_review TEXT,
                last_review TEXT,
                quality INTEGER
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS review_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                start_time TEXT,
                end_time TEXT,
                items_reviewed INTEGER,
                avg_quality REAL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS review_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER,
                item_id TEXT,
                quality INTEGER,
                response_time REAL,
                timestamp TEXT
            )
        """)

        conn.commit()
        conn.close()

    def add_item(self, user_id: str, subject: str, topic: str,
                 subtopic: str, question: str, answer: str) -> ReviewItem:
        """Add a new item for review."""
        item = ReviewItem(
            id=f"ri_{subject}_{topic}_{subtopic}_{datetime.now().strftime('%Y%m%d%H%M%S')}",
            user_id=user_id,
            subject=subject,
            topic=topic,
            subtopic=subtopic,
            question=question,
            answer=answer,
            next_review=datetime.now()
        )

        self._save_item(item)
        return item

    def add_items_from_quiz(self, user_id: str, quiz_results: Dict[str, Any]) -> List[ReviewItem]:
        """Add review items from quiz results (incorrect answers)."""
        items = []

        for result in quiz_results.get("results", []):
            if not result.get("correct", False):
                # Get question details (would need to be passed in real implementation)
                item = ReviewItem(
                    id=f"ri_{result['question_id']}_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    user_id=user_id,
                    subject=quiz_results.get("subject", "unknown"),
                    topic=quiz_results.get("topic", "unknown"),
                    subtopic="quiz_review",
                    question=f"Question ID: {result['question_id']}",
                    answer=result.get("correct_answer", ""),
                    next_review=datetime.now() + timedelta(days=1)  # Review soon
                )
                self._save_item(item)
                items.append(item)

        return items

    def get_due_items(self, user_id: str, limit: int = 20) -> List[ReviewItem]:
        """Get items due for review."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        now = datetime.now().isoformat()
        cursor.execute("""
            SELECT * FROM review_items
            WHERE user_id = ? AND next_review <= ?
            ORDER BY next_review ASC
            LIMIT ?
        """, (user_id, now, limit))

        rows = cursor.fetchall()
        conn.close()

        items = []
        for row in rows:
            items.append(ReviewItem(
                id=row[0],
                user_id=row[1],
                subject=row[2],
                topic=row[3],
                subtopic=row[4],
                question=row[5],
                answer=row[6],
                interval_index=row[7],
                ease_factor=row[8],
                repetitions=row[9],
                next_review=datetime.fromisoformat(row[10]) if row[10] else datetime.now(),
                last_review=datetime.fromisoformat(row[11]) if row[11] else None,
                quality=row[12]
            ))

        return items

    def review_item(self, item: ReviewItem, quality: int,
                    response_time: float = 0.0) -> ReviewItem:
        """Process a review with quality rating (0-5).

        SM-2 Algorithm:
        - quality 0-2: Failed, reset interval
        - quality 3: Passed with difficulty
        - quality 4: Passed
        - quality 5: Passed easily
        """
        if quality < 0 or quality > 5:
            raise ValueError("Quality must be 0-5")

        item.quality = quality
        item.last_review = datetime.now()

        if quality < 3:
            # Failed - reset
            item.interval_index = 0
            item.repetitions = 0
            item.ease_factor = max(1.3, item.ease_factor - 0.2)
            item.next_review = datetime.now() + timedelta(days=1)
        else:
            # Passed
            if item.repetitions == 0:
                item.interval_index = 0
            elif item.repetitions == 1:
                item.interval_index = 1
            else:
                item.interval_index = min(len(SM2_INTERVALS) - 1, item.interval_index + 1)

            item.repetitions += 1

            # Update ease factor
            item.ease_factor = max(1.3, item.ease_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)))

            # Calculate next interval
            if item.interval_index < len(SM2_INTERVALS):
                days = SM2_INTERVALS[item.interval_index]
            else:
                # Exponential growth beyond predefined intervals
                days = int(SM2_INTERVALS[-1] * (item.ease_factor ** (item.interval_index - len(SM2_INTERVALS) + 1)))

            item.next_review = datetime.now() + timedelta(days=days)

        self._save_item(item)
        return item

    def start_session(self, user_id: str, max_items: int = 20) -> ReviewSession:
        """Start a review session."""
        items = self.get_due_items(user_id, limit=max_items)

        session = ReviewSession(
            user_id=user_id,
            items=items,
            start_time=datetime.now()
        )

        return session

    def complete_session(self, session: ReviewSession,
                         results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Complete a review session."""
        session.end_time = datetime.now()
        session.results = results

        # Process each result
        for result in results:
            item_id = result.get("item_id")
            quality = result.get("quality", 0)
            response_time = result.get("response_time", 0.0)

            # Find item
            item = next((i for i in session.items if i.id == item_id), None)
            if item:
                self.review_item(item, quality, response_time)

        # Calculate session stats
        total_items = len(session.items)
        reviewed = len([r for r in results if "quality" in r])
        avg_quality = sum(r.get("quality", 0) for r in results) / reviewed if reviewed > 0 else 0

        # Save session
        self._save_session(session, avg_quality)

        return {
            "session_duration": (session.end_time - session.start_time).total_seconds(),
            "items_due": len(session.items),
            "items_reviewed": reviewed,
            "average_quality": avg_quality,
            "next_review_due": self._get_next_review_date(session.user_id)
        }

    def _get_next_review_date(self, user_id: str) -> Optional[datetime]:
        """Get next review due date."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT MIN(next_review) FROM review_items
            WHERE user_id = ?
        """, (user_id,))

        row = cursor.fetchone()
        conn.close()

        if row and row[0]:
            return datetime.fromisoformat(row[0])
        return None

    def get_stats(self, user_id: str) -> Dict[str, Any]:
        """Get spaced repetition statistics."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Total items
        cursor.execute("SELECT COUNT(*) FROM review_items WHERE user_id = ?", (user_id,))
        total = cursor.fetchone()[0]

        # Due now
        cursor.execute("""
            SELECT COUNT(*) FROM review_items
            WHERE user_id = ? AND next_review <= ?
        """, (user_id, datetime.now().isoformat()))
        due = cursor.fetchone()[0]

        # Average ease factor
        cursor.execute("SELECT AVG(ease_factor) FROM review_items WHERE user_id = ?", (user_id,))
        avg_ease = cursor.fetchone()[0] or 2.5

        # Items by interval
        cursor.execute("""
            SELECT interval_index, COUNT(*) FROM review_items
            WHERE user_id = ?
            GROUP BY interval_index
        """, (user_id,))
        intervals = dict(cursor.fetchall())

        # Recent reviews
        cursor.execute("""
            SELECT COUNT(*) FROM review_results r
            JOIN review_sessions s ON r.session_id = s.id
            WHERE s.user_id = ? AND s.start_time >= date('now', '-7 days')
        """, (user_id,))
        recent_reviews = cursor.fetchone()[0]

        conn.close()

        return {
            "total_items": total,
            "due_now": due,
            "average_ease_factor": round(avg_ease, 2),
            "intervals": intervals,
            "reviews_last_7_days": recent_reviews,
            "next_review_due": self._get_next_review_date(user_id)
        }

    def _save_item(self, item: ReviewItem):
        """Save review item to database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR REPLACE INTO review_items
            (id, user_id, subject, topic, subtopic, question, answer,
             interval_index, ease_factor, repetitions, next_review,
             last_review, quality)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item.id, item.user_id, item.subject, item.topic, item.subtopic,
            item.question, item.answer, item.interval_index, item.ease_factor,
            item.repetitions, item.next_review.isoformat(),
            item.last_review.isoformat() if item.last_review else None,
            item.quality
        ))

        conn.commit()
        conn.close()

    def _save_session(self, session: ReviewSession, avg_quality: float):
        """Save review session."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO review_sessions
            (user_id, start_time, end_time, items_reviewed, avg_quality)
            VALUES (?, ?, ?, ?, ?)
        """, (
            session.user_id,
            session.start_time.isoformat(),
            session.end_time.isoformat() if session.end_time else None,
            len(session.items),
            avg_quality
        ))

        session_id = cursor.lastrowid

        for result in session.results:
            cursor.execute("""
                INSERT INTO review_results
                (session_id, item_id, quality, response_time, timestamp)
                VALUES (?, ?, ?, ?, ?)
            """, (
                session_id,
                result.get("item_id"),
                result.get("quality"),
                result.get("response_time"),
                datetime.now().isoformat()
            ))

        conn.commit()
        conn.close()