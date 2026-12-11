"""
Social Media Management - Team Manager
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from datetime import datetime
import uuid


@dataclass
class TeamMember:
    """Team member."""
    id: str
    email: str
    name: str
    role: str  # admin, manager, analyst, creator
    permissions: List[str]
    joined_at: datetime
    status: str = "active"  # active, invited, suspended


@dataclass
class Task:
    """Task assignment."""
    id: str
    team_member_id: str
    task_type: str  # content_review, scheduling, analytics, engagement
    description: str
    due_date: datetime
    status: str = "pending"  # pending, in_progress, completed, overdue
    created_at: datetime = None


class TeamManager:
    """Team collaboration management."""

    def __init__(self, config):
        self.config = config
        self.members: Dict[str, TeamMember] = {}
        self.tasks: Dict[str, Task] = {}

        # Initialize with current user as admin
        admin = TeamMember(
            id="admin_001",
            email="admin@example.com",
            name="Admin User",
            role="admin",
            permissions=["all"],
            joined_at=datetime.now()
        )
        self.members[admin.id] = admin

    def invite(self, email: str, role: str, permissions: List[str]) -> Dict[str, Any]:
        """Invite a team member."""
        # Check if already exists
        for member in self.members.values():
            if member.email == email:
                return {"sent": False, "reason": "Email already registered"}

        valid_roles = ["admin", "manager", "analyst", "creator"]
        if role not in valid_roles:
            return {"sent": False, "reason": f"Invalid role. Must be one of: {valid_roles}"}

        valid_permissions = ["analytics", "reporting", "scheduling", "publishing",
                           "engagement", "content_review", "team_management", "billing"]
        invalid_perms = [p for p in permissions if p not in valid_permissions]
        if invalid_perms:
            return {"sent": False, "reason": f"Invalid permissions: {invalid_perms}"}

        member = TeamMember(
            id=f"member_{uuid.uuid4().hex[:8]}",
            email=email,
            name=email.split("@")[0],
            role=role,
            permissions=permissions,
            joined_at=datetime.now(),
            status="invited"
        )

        self.members[member.id] = member

        # In real implementation, would send invitation email
        return {
            "sent": True,
            "member_id": member.id,
            "email": member.email,
            "role": member.role,
            "permissions": member.permissions,
            "status": member.status
        }

    def list_members(self) -> Dict[str, Any]:
        """List all team members."""
        return {
            "members": [
                {
                    "id": m.id,
                    "name": m.name,
                    "email": m.email,
                    "role": m.role,
                    "permissions": m.permissions,
                    "status": m.status,
                    "joined_at": m.joined_at.isoformat()
                }
                for m in self.members.values()
            ],
            "total": len(self.members)
        }

    def remove_member(self, member_id: str) -> bool:
        """Remove a team member."""
        if member_id in self.members and member_id != "admin_001":
            del self.members[member_id]
            return True
        return False

    def update_role(self, member_id: str, new_role: str) -> bool:
        """Update member role."""
        if member_id in self.members and member_id != "admin_001":
            self.members[member_id].role = new_role
            return True
        return False

    def assign_task(self, team_member_id: str,
                      task_type: str,
                      description: str,
                      due_date: str) -> Dict[str, Any]:
        """Assign task to team member."""
        if team_member_id not in self.members:
            return {"assigned": False, "reason": "Member not found"}

        valid_task_types = ["content_review", "scheduling", "analytics", "engagement",
                           "content_creation", "community_management"]
        if task_type not in valid_task_types:
            return {"assigned": False, "reason": f"Invalid task type: {task_type}"}

        try:
            due = datetime.fromisoformat(due_date)
        except ValueError:
            return {"assigned": False, "reason": "Invalid date format. Use ISO format (YYYY-MM-DD)"}

        task = Task(
            id=f"task_{uuid.uuid4().hex[:8]}",
            team_member_id=team_member_id,
            task_type=task_type,
            description=description,
            due_date=due,
            created_at=datetime.now()
        )

        self.tasks[task.id] = task

        return {
            "assigned": True,
            "task_id": task.id,
            "team_member_id": task.team_member_id,
            "task_type": task.task_type,
            "description": task.description,
            "due_date": task.due_date.isoformat(),
            "status": task.status
        }

    def list_tasks(self, member_id: str = None, status: str = None) -> List[Dict[str, Any]]:
        """List tasks, optionally filtered."""
        tasks = list(self.tasks.values())

        if member_id:
            tasks = [t for t in tasks if t.team_member_id == member_id]
        if status:
            tasks = [t for t in tasks if t.status == status]

        return [
            {
                "id": t.id,
                "team_member_id": t.team_member_id,
                "task_type": t.task_type,
                "description": t.description,
                "due_date": t.due_date.isoformat(),
                "status": t.status,
                "created_at": t.created_at.isoformat()
            }
            for t in tasks
        ]

    def update_task_status(self, task_id: str, new_status: str) -> bool:
        """Update task status."""
        if task_id in self.tasks:
            self.tasks[task_id].status = new_status
            return True
        return False