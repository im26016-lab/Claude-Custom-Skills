---
name: "social-media-management"
description: "Comprehensive social media management platform for content planning, scheduling, analytics, and audience engagement across all major platforms."
version: "1.0.0"
author: "JARVIS"
license: "MIT"
category: "social-media"
tags: ["social-media", "management", "scheduling", "analytics", "content", "engagement", "platforms"]
---

# Social Media Management

## Overview

A complete social media management platform for planning, scheduling, analyzing, and optimizing content across all major social media platforms. Features content calendars, multi-platform scheduling, performance analytics, audience insights, and engagement optimization.

## Capabilities

- **Content Planning**: Content calendars, post ideation, hashtag research, content themes
- **Multi-Platform Scheduling**: Schedule posts for Instagram, Facebook, Twitter, LinkedIn, TikTok, YouTube
- **Automated Posting**: Automatic publishing at optimal times, draft management, approval workflows
- **Performance Analytics**: Reach, engagement, impressions, follower growth, platform-specific metrics
- **Audience Insights**: Demographics, peak activity times, content preferences, growth patterns
- **Engagement Optimization**: Respond to comments, moderate discussions, engagement tracking
- **Reporting**: Automated reports, custom dashboards, export to PDF/Excel
- **Team Collaboration**: Role-based permissions, task assignment, workflow approvals

## Installation

```bash
# 1. Copy to skills directory
cp -r social-media-management ~/.claude/skills/

# 2. Install Python dependencies
pip install -r social-media-management/requirements.txt --break-system-packages

# 3. Verify installation
python social-media-management/scripts/verify_install.py

# 4. Test with demo
python social-media-management/scripts/create_demo.py --output ~/social_media_demo.json
```

## Quick Start

### Create Content Calendar
```bash
socialmgr create-calendar \
  --month December 2024 \
  --platforms instagram twitter linkedin \
  --posts-per-week 3 \
  --output calendar.json
```

### Schedule Posts
```bash
socialmgr schedule-posts \
  --calendar calendar.json \
  --optimal-times true \
  --auto-publish false \
  --output scheduled.json
```

### Review Analytics
```bash
socialmgr analytics \
  --platform instagram \
  --date-range "last 30 days" \
  --metrics engagement reach followers \
  --output analytics.json
```

### Generate Report
```bash
socialmgr report \
  --type monthly \
  --platforms all \
  --output /reports/monthly_report.pdf
```

## CLI Commands

```
socialmgr create-calendar      Create content calendar
socialmgr schedule-posts       Schedule posts from calendar
socialmgr analytics            View performance analytics
socialmgr report               Generate analytics report
socialmgr content-ideas        Generate post ideas
socialmgr hashtag-research     Research hashtags
socialmgr engagement           Track engagement
socialmgr team                 Manage team collaboration
socialmgr settings             Configure settings
```

## Configuration

### config.yaml
```yaml
# Platform configurations
platforms:
  instagram:
    api_type: "instagram-basic-display"  # or "instagram-content"
    optimal_posting_times:
      - "09:00"
      - "13:00"
      - "18:00"
    timezone: "UTC"
    
  facebook:
    api_type: "facebook-graph"
    optimal_posting_times:
      - "09:00"
      - "14:00"
      - "19:00"
    timezone: "UTC"
    
  twitter:
    api_type: "twitter-v2"
    optimal_posting_times:
      - "08:00"
      - "12:00"
      - "17:00"
    timezone: "UTC"
    
  linkedin:
    api_type: "linkedin-api"
    optimal_posting_times:
      - "09:00"
      - "13:00"
      - "17:00"
    timezone: "UTC"
    
  tiktok:
    api_type: "tiktok-basic"
    optimal_posting_times:
      - "10:00"
      - "16:00"
      - "21:00"
    timezone: "UTC"

# Scheduling settings
scheduling:
  auto_publish: false
  optimal_times_enabled: true
  time_buffer_minutes: 15
  max_retries: 3

# Analytics settings
analytics:
  default_date_range: "last 30 days"
  metrics:
    - engagement
    - reach
    - impressions
    - followers
    - clicks
  comparison_period: "previous 30 days"

# Content settings
content:
  default_hashtags: "#marketing #business #growth"
  max_hashtags: 30
  character_limits:
    instagram: 2200
    twitter: 280
    linkedin: 3000
    facebook: 2500

# Reporting settings
reporting:
  formats: ["pdf", "excel", "json"]
  default_frequency: "monthly"
  include_comparisons: true
  include_visualizations: true
```

## Python API

```python
from social_media import SocialMediaManager, ContentCalendar, Analytics

# Initialize manager
sm = SocialMediaManager(config_path="config.yaml")

# Create content calendar
calendar = sm.create_calendar(
    month="December 2024",
    platforms=["instagram", "twitter", "linkedin"],
    posts_per_week=3
)

# Schedule posts at optimal times
scheduled = sm.schedule_posts(
    calendar=calendar,
    auto_publish=False,
    optimal_times=True
)

# Get analytics for a platform
analysis = sm.get_analytics(
    platform="instagram",
    date_range="last 30 days",
    metrics=["engagement", "reach", "followers"]
)

# Generate report
report = sm.generate_report(
    report_type="monthly",
    platforms=["instagram", "twitter"],
    include_visualizations=True
)

# Generate post ideas
ideas = sm.generate_content_ideas(
    niche="personal branding",
    count=10,
    platforms=["instagram", "linkedin"]
)

# Research hashtags
hashtags = sm.research_hashtags(
    topic="social media marketing",
    platform="instagram",
    count=30
)

# Track engagement
engagement = sm.track_engagement(
    post_ids=["post123", "post456"],
    respond_to_comments=True
)
```

## Content Planning

### Create Content Calendar
```python
from social_media import SocialMediaManager
import json

sm = SocialMediaManager(config_path="config.yaml")

calendar = sm.create_calendar(
    month="December 2024",
    platforms=["instagram", "twitter", "linkedin", "facebook"],
    posts_per_week=4,
    themes=[
        {"week": 1, "theme": "product-showcase", "focus": "highlight new features"},
        {"week": 2, "theme": "behind-scenes", "focus": "team and process"},
        {"week": 3, "theme": "customer-stories", "focus": "share user success"},
        {"week": 4, "theme": "weekly-recap", "focus": " summarize achievements"}
    ]
)

# Output calendar structure
print(calendar.keys())
# ['month', 'year', 'platforms', 'weekly_schedule', 'total_posts']

# Weekly schedule example
weekly = calendar["weekly_schedule"]
for week_num, week_data in weekly.items():
    print(f"Week {week_num}: {week_data['theme']} - {week_data['posts']} posts")
```

### Generate Post Ideas
```python
from social_media import SocialMediaManager

sm = SocialMediaManager(config_path="config.yaml")

ideas = sm.generate_content_ideas(
    niche="personal AI tutoring",
    count=10,
    platforms=["instagram", "linkedin", "twitter"],
    include_hashtags=True
)

for i, idea in enumerate(ideas, 1):
    print(f"{i}. {idea['text']}")
    print(f"   Platforms: {', '.join(idea['platforms'])}")
    print(f"   Hashtags: {', '.join(idea['hashtags'])}")
    print(f"   Best time: {idea['optimal_time']}")
    print()
```

### Research Hashtags
```python
from social_media import SocialMediaManager

sm = SocialMediaManager(config_path="config.yaml")

hashtags = sm.research_hashtags(
    topic="graphic design",
    platform="instagram",
    count=30,
    include_metrics=True
)

# Print top hashtags
print("Top 10 hashtags:")
for i, tag in enumerate(hashtags[:10], 1):
    print(f"  {i}. {tag['hashtag']} - {tag['posts']} posts, {tag['difficulty']} difficulty")

# Print related hashtags
print("\nRelated hashtags:")
for tag in hashtags[10:20]:
    print(f"  - {tag['hashtag']}")
```

## Analytics & Reporting

### Get Analytics
```python
from social_media import SocialMediaManager
import json

sm = SocialMediaManager(config_path="config.yaml")

analysis = sm.get_analytics(
    platform="instagram",
    date_range="last 30 days",
    metrics=["engagement", "reach", "impressions", "followers", "profile_visits"],
    comparison_period="previous 30 days",
    granularity="day"
)

# Print summary
print(f"Total engagement: {analysis['summary']['total_engagement']}")
print(f"Total reach: {analysis['summary']['total_reach']}")
print(f"Follower growth: {analysis['summary']['follower_growth']}")
print(f"Top performing day: {analysis['top_performing_day']}")

# Print daily breakdown
for day in analysis["daily_breakdown"]:
    print(f"  {day['date']}: engagement={day['engagement']}, reach={day['reach']}")

# Print platform comparison if multiple platforms
if "platforms_comparison" in analysis:
    for platform, data in analysis["platforms_comparison"].items():
        print(f"  {platform}: {data['follower_growth']} follower growth")
```

### Generate Report
```python
from social_media import SocialMediaManager
from pathlib import Path

sm = SocialMediaManager(config_path="config.yaml")

report = sm.generate_report(
    report_type="monthly",
    platforms=["instagram", "twitter", "linkedin"],
    date_range="last 90 days",
    include_visualizations=True,
    output_path="/reports/monthly_report_q4_2024.pdf"
)

print(f"Report generated: {report['file_path']}")
print(f"Report type: {report['report_type']}")
print(f"Platforms covered: {report['platforms_covered']}")
print(f"Metrics included: {report['metrics_included']}")
```

## Engagement Management

### Track Engagement
```python
from social_media import SocialMediaManager

sm = SocialMediaManager(config_path="config.yaml")

engagement = sm.track_engagement(
    post_ids=["ig_123456789_abcdefg", "tw_987654321_xyz"],
    respond_to_comments=True,
    auto_reply={
        "enabled": True,
        "template": "Thanks for the comment! 👍",
        "keywords": ["question", "help", "thanks"]
    }
)

print(f"Comments analyzed: {engagement['comments_analyzed']}")
print(f"Comments responded: {engagement['comments_responded']}")
print(f"Engagement rate: {engagement['engagement_rate']}")
print(f"Sentiment distribution: {engagement['sentiment_distribution']}")
```

## Team Collaboration

### Manage Team
```python
from social_media import SocialMediaManager

sm = SocialMediaManager(config_path="config.yaml")

# Invite team member
result = sm.invite_team_member(
    email="team member@example.com",
    role="analyst",
    permissions=["analytics", "reporting"]
)

print(f"Invitation sent: {result['sent']}")
print(f"Role: {result['role']}")
print(f"Permissions: {result['permissions']}")

# List team members
team = sm.list_team_members()
for member in team["members"]:
    print(f"  {member['name']}: {member['role']} - {member['permissions']}")

# Assign task
task = sm.assign_task(
    team_member_id="member123",
    task_type="content_review",
    description="Review and approve Q4 content calendar",
    due_date="2024-12-15"
)

print(f"Task assigned: {task['task_id']}")
print(f"Due date: {task['due_date']}")
```

## Content Ideation

### Generate Post Ideas
```python
from social_media import SocialMediaManager

sm = SocialMediaManager(config_path="config.yaml")

ideas = sm.generate_content_ideas(
    niche="educational technology",
    count=15,
    platforms=["instagram", "twitter", "linkedin", "facebook"],
    include_hashtags=True,
    include_optimal_times=True
)

# Categorize by platform
for idea in ideas:
    print(f"Platform: {', '.join(idea['platforms'])}")
    print(f"  Text: {idea['text'][:80]}...")
    print(f"  Hashtags: {', '.join(idea['hashtags'][:5])}")
    print(f"  Optimal time: {idea['optimal_time']}")
    print()
```

## Hashtag Research

### Research Hashtags
```python
from social_media import SocialMediaManager

sm = SocialMediaManager(config_path="config.yaml")

hashtags = sm.research_hashtags(
    topic="sustainable living",
    platform="twitter",
    count=50,
    include_metrics=True,
    include_related=True
)

# Print hashtag difficulty spectrum
print("Low difficulty (easy to rank):")
for tag in hashtags[:15]:
    if tag["difficulty"] == "low":
        print(f"  {tag['hashtag']}")

print("\nMedium difficulty:")
for tag in hashtags[15:35]:
    if tag["difficulty"] == "medium":
        print(f"  {tag['hashtag']}")

print("\nHigh difficulty (competitive):")
for tag in hashtags[35:]:
    if tag["difficulty"] == "high":
        print(f"  {tag['hashtag']}")
```

## Requirements

```
requests==2.31.0
python-dotenv==1.0.0
pandas==2.1.0
numpy==1.26.0
pytest==7.4.3
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| API authentication fails | Check API keys and tokens, ensure proper scopes |
| Rate limiting exceeded | Reduce request frequency, implement exponential backoff |
| Calendar generation errors | Verify month format (e.g., "December 2024"), check platform availability |
| Analytics data gaps | Ensure proper API connections, check date ranges |
| Report generation fails | Verify output directory permissions, check format compatibility |

## License

MIT License - Feel free to modify and distribute.

## Known Limitations

- **Tested**: Content calendar creation, basic scheduling, analytics data retrieval, report generation, hashtag research
- **Untested**: Actual API posting to social platforms, real-time engagement tracking, multi-user authentication flows
- **Requires**: API keys and tokens for each connected social platform
- **Rate Limits**: Respect each platform's API rate limits to avoid temporary blocks
- **Data Availability**: Historical data availability varies by platform and API tier

---