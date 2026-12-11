"""
Personal AI Tutor - Progress Tracker
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from collections import defaultdict
import json
import sqlite3
import os


@dataclass
class UserProgress:
    """User progress for a subject/topic."""
    user_id: str
    subject: str
    topic: str
    mastery: float = 0.0  # 0.0 to 1.0
    quiz_scores: List[float] = field(default_factory=list)
    weaknesses: List[str] = field(default_factory=list)
    last_review: Optional[datetime] = None
    next_review: Optional[datetime] = None
    total_time_spent: int = 0  # minutes
    lessons_completed: int = 0
    quizzes_taken: int = 0
    average_score: float = 0.0
    streak_days: int = 0
    last_active: Optional[datetime] = None


class ProgressTracker:
    """Track user learning progress."""

    def __init__(self, db_path: str = "data/progress.db"):
        self.db_path = db_path
        self._init_database()

    def _init_database(self):
        """Initialize SQLite database."""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_progress (
                user_id TEXT,
                subject TEXT,
                topic TEXT,
                mastery REAL,
                quiz_scores TEXT,
                weaknesses TEXT,
                last_review TEXT,
                next_review TEXT,
                total_time_spent INTEGER,
                lessons_completed INTEGER,
                quizzes_taken INTEGER,
                average_score REAL,
                streak_days INTEGER,
                last_active TEXT,
                PRIMARY KEY (user_id, subject, topic)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS session_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                subject TEXT,
                topic TEXT,
                session_type TEXT,
                score REAL,
                time_spent INTEGER,
                details TEXT,
                timestamp TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS spaced_repetition (
                user_id TEXT,
                subject TEXT,
                topic TEXT,
                subtopic TEXT,
                interval_index INTEGER,
                next_review TEXT,
                ease_factor REAL,
                repetitions INTEGER,
                PRIMARY KEY (user_id, subject, topic, subtopic)
            )
        """)

        conn.commit()
        conn.close()

    def get_progress(self, user_id: str, subject: str, topic: str) -> Optional[UserProgress]:
        """Get user progress for a topic."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM user_progress
            WHERE user_id = ? AND subject = ? AND topic = ?
        """, (user_id, subject, topic))

        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        return UserProgress(
            user_id=row[0],
            subject=row[1],
            topic=row[2],
            mastery=row[3],
            quiz_scores=json.loads(row[4]) if row[4] else [],
            weaknesses=json.loads(row[5]) if row[5] else [],
            last_review=datetime.fromisoformat(row[6]) if row[6] else None,
            next_review=datetime.fromisoformat(row[7]) if row[7] else None,
            total_time_spent=row[8],
            lessons_completed=row[9],
            quizzes_taken=row[10],
            average_score=row[11],
            streak_days=row[12],
            last_active=datetime.fromisoformat(row[13]) if row[13] else None
        )

    def update_progress(self, user_id: str, subject: str, topic: str,
                        mastery: float = None, quiz_score: float = None,
                        time_spent: int = 0, lesson_completed: bool = False,
                        quiz_taken: bool = False, weakness: str = None) -> UserProgress:
        """Update user progress."""
        progress = self.get_progress(user_id, subject, topic)

        if not progress:
            progress = UserProgress(user_id=user_id, subject=subject, topic=topic)

        # Update fields
        if mastery is not None:
            progress.mastery = max(0.0, min(1.0, mastery))

        if quiz_score is not None:
            progress.quiz_scores.append(quiz_score)
            progress.quizzes_taken += 1
            if progress.quiz_scores:
                progress.average_score = sum(progress.quiz_scores) / len(progress.quiz_scores)
            # Update mastery based on quiz performance
            if quiz_score >= 0.8:
                progress.mastery = min(1.0, progress.mastery + 0.1)
            elif quiz_score < 0.5:
                progress.mastery = max(0.0, progress.mastery - 0.05)

        progress.total_time_spent += time_spent

        if lesson_completed:
            progress.lessons_completed += 1

        if quiz_taken:
            progress.quizzes_taken += 1

        if weakness and weakness not in progress.weaknesses:
            progress.weaknesses.append(weakness)

        progress.last_active = datetime.now()

        # Save to database
        self._save_progress(progress)

        return progress

    def _save_progress(self, progress: UserProgress):
        """Save progress to database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR REPLACE INTO user_progress
            (user_id, subject, topic, mastery, quiz_scores, weaknesses,
             last_review, next_review, total_time_spent, lessons_completed,
             quizzes_taken, average_score, streak_days, last_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            progress.user_id, progress.subject, progress.topic,
            progress.mastery,
            json.dumps(progress.quiz_scores),
            json.dumps(progress.weaknesses),
            progress.last_review.isoformat() if progress.last_review else None,
            progress.next_review.isoformat() if progress.next_review else None,
            progress.total_time_spent,
            progress.lessons_completed,
            progress.quizzes_taken,
            progress.average_score,
            progress.streak_days,
            progress.last_active.isoformat() if progress.last_active else None
        ))

        conn.commit()
        conn.close()

    def log_session(self, user_id: str, subject: str, topic: str,
                    session_type: str, score: float, time_spent: int,
                    details: Dict[str, Any] = None):
        """Log a study session."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO session_log
            (user_id, subject, topic, session_type, score, time_spent, details, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, subject, topic, session_type, score, time_spent,
              json.dumps(details) if details else None, datetime.now().isoformat()))

        conn.commit()
        conn.close()

    def get_session_history(self, user_id: str, subject: str = None,
                            topic: str = None, limit: int = 50) -> List[Dict[str, Any]]:
        """Get session history."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = "SELECT * FROM session_log WHERE user_id = ?"
        params = [user_id]

        if subject:
            query += " AND subject = ?"
            params.append(subject)
        if topic:
            query += " AND topic = ?"
            params.append(topic)

        query += " ORDER BY timestamp DESC LIMIT ?"
        params.append(limit)

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "id": row[0],
                "user_id": row[1],
                "subject": row[2],
                "topic": row[3],
                "session_type": row[4],
                "score": row[5],
                "time_spent": row[6],
                "details": json.loads(row[7]) if row[7] else {},
                "timestamp": row[8]
            }
            for row in rows
        ]

    def get_dashboard(self, user_id: str) -> Dict[str, Any]:
        """Get user dashboard data."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Get all progress for user
        cursor.execute("SELECT * FROM user_progress WHERE user_id = ?", (user_id,))
        rows = cursor.fetchall()

        subjects = defaultdict(lambda: {"topics": {}, "total_mastery": 0.0, "topic_count": 0})

        for row in rows:
            subject = row[1]
            topic = row[2]
            mastery = row[3]

            subjects[subject]["topics"][topic] = {
                "mastery": mastery,
                "quiz_scores": json.loads(row[4]) if row[4] else [],
                "weaknesses": json.loads(row[5]) if row[5] else [],
                "lessons_completed": row[9],
                "quizzes_taken": row[10],
                "average_score": row[11]
            }
            subjects[subject]["total_mastery"] += mastery
            subjects[subject]["topic_count"] += 1

        # Calculate average mastery per subject
        for subject, data in subjects.items():
            if data["topic_count"] > 0:
                data["avg_mastery"] = data["total_mastery"] / data["topic_count"]
            else:
                data["avg_mastery"] = 0.0

        # Get recent activity
        cursor.execute("""
            SELECT * FROM session_log
            WHERE user_id = ?
            ORDER BY timestamp DESC LIMIT 10
        """, (user_id,))
        recent_rows = cursor.fetchall()

        recent_activity = [
            {
                "subject": row[2],
                "topic": row[3],
                "type": row[4],
                "score": row[5],
                "time": row[6],
                "timestamp": row[8]
            }
            for row in recent_rows
        ]

        # Calculate streak
        streak = self._calculate_streak(user_id)

        conn.close()

        return {
            "subjects": dict(subjects),
            "recent_activity": recent_activity,
            "streak_days": streak,
            "total_topics": sum(len(s["topics"]) for s in subjects.values()),
            "overall_mastery": sum(s["avg_mastery"] for s in subjects.values()) / len(subjects) if subjects else 0
        }

    def _calculate_streak(self, user_id: str) -> int:
        """Calculate current streak in days."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT DISTINCT date(timestamp) FROM session_log
            WHERE user_id = ?
            ORDER BY date(timestamp) DESC
        """, (user_id,))

        dates = [datetime.fromisoformat(row[0]).date() for row in cursor.fetchall()]
        conn.close()

        if not dates:
            return 0

        streak = 1
        current = dates[0]

        for i in range(1, len(dates)):
            expected = current - timedelta(days=1)
            if dates[i] == expected:
                streak += 1
                current = dates[i]
            elif dates[i] < expected:
                break

        return streak

    def get_weaknesses(self, user_id: str, subject: str = None) -> List[str]:
        """Get all weaknesses for a user."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = "SELECT weaknesses FROM user_progress WHERE user_id = ?"
        params = [user_id]

        if subject:
            query += " AND subject = ?"
            params.append(subject)

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        all_weaknesses = []
        for row in rows:
            if row[0]:
                all_weaknesses.extend(json.loads(row[0]))

        return list(set(all_weaknesses))

    def set_next_review(self, user_id: str, subject: str, topic: str,
                        next_review: datetime):
        """Set next review date."""
        progress = self.get_progress(user_id, subject, topic)
        if progress:
            progress.next_review = next_review
            self._save_progress(progress)

    def get_due_reviews(self, user_id: str) -> List[Dict[str, Any]]:
        """Get topics due for review."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        now = datetime.now().isoformat()
        cursor.execute("""
            SELECT subject, topic, next_review FROM user_progress
            WHERE user_id = ? AND next_review IS NOT NULL AND next_review <= ?
        """, (user_id, now))

        rows = cursor.fetchall()
        conn.close()

        return [
            {"subject": row[0], "topic": row[1], "due_date": row[2]}
            for row in rows
        ]