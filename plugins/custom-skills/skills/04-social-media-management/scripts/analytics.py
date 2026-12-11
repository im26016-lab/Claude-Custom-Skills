"""
Social Media Management - Analytics Engine
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import random


@dataclass
class MetricData:
    """Single metric data point."""
    date: str
    value: float
    platform: str
    metric: str


class AnalyticsEngine:
    """Analytics analysis engine."""

    def __init__(self, config):
        self.config = config

    def analyze(self, platform: str,
                date_range: str = "last 30 days",
                metrics: List[str] = None,
                comparison_period: str = "previous 30 days",
                granularity: str = "day") -> Dict[str, Any]:
        """Analyze platform metrics."""
        metrics = metrics or ["engagement", "reach", "impressions", "followers", "clicks"]

        # Parse date range
        end_date = datetime.now()
        if date_range == "last 30 days":
            start_date = end_date - timedelta(days=30)
        elif date_range == "last 7 days":
            start_date = end_date - timedelta(days=7)
        elif date_range == "last 90 days":
            start_date = end_date - timedelta(days=90)
        else:
            start_date = end_date - timedelta(days=30)

        # Generate mock data (in real implementation, would fetch from APIs)
        daily_data = self._generate_mock_data(platform, metrics, start_date, end_date, granularity)

        # Calculate summary
        summary = self._calculate_summary(daily_data, metrics)

        # Compare with previous period
        comparison = self._compare_periods(platform, metrics, start_date, end_date, granularity)

        return {
            "platform": platform,
            "date_range": date_range,
            "granularity": granularity,
            "metrics_analyzed": metrics,
            "daily_breakdown": daily_data,
            "summary": summary,
            "comparison": comparison,
            "insights": self._generate_insights(summary, comparison),
            "recommendations": self._generate_recommendations(summary, comparison)
        }

    def _generate_mock_data(self, platform: str, metrics: List[str],
                            start_date: datetime, end_date: datetime,
                            granularity: str) -> List[Dict[str, Any]]:
        """Generate mock daily data."""
        data = []
        current = start_date
        while current <= end_date:
            day_data = {"date": current.strftime("%Y-%m-%d")}
            for metric in metrics:
                # Base values by platform
                base_values = {
                    "engagement": {"instagram": 1000, "twitter": 500, "linkedin": 200, "facebook": 800, "tiktok": 2000},
                    "reach": {"instagram": 5000, "twitter": 3000, "linkedin": 1000, "facebook": 4000, "tiktok": 15000},
                    "impressions": {"instagram": 8000, "twitter": 4000, "linkedin": 1500, "facebook": 6000, "tiktok": 25000},
                    "followers": {"instagram": 10000, "twitter": 5000, "linkedin": 2000, "facebook": 8000, "tiktok": 50000},
                    "clicks": {"instagram": 200, "twitter": 100, "linkedin": 50, "facebook": 150, "tiktok": 500}
                }
                base = base_values.get(metric, {}).get(platform, 100)
                # Add some variance
                variance = random.uniform(0.8, 1.3)
                day_data[metric] = int(base * variance)
            data.append(day_data)
            current += timedelta(days=1)
        return data

    def _calculate_summary(self, daily_data: List[Dict], metrics: List[str]) -> Dict[str, Any]:
        """Calculate summary statistics."""
        summary = {}
        for metric in metrics:
            values = [d.get(metric, 0) for d in daily_data]
            if values:
                summary[f"total_{metric}"] = sum(values)
                summary[f"avg_{metric}"] = sum(values) / len(values)
                summary[f"max_{metric}"] = max(values)
                summary[f"min_{metric}"] = min(values)
        return summary

    def _compare_periods(self, platform: str, metrics: List[str],
                         start_date: datetime, end_date: datetime,
                         granularity: str) -> Dict[str, Any]:
        """Compare with previous period."""
        # Generate previous period data
        prev_end = start_date - timedelta(days=1)
        prev_start = prev_end - timedelta(days=(end_date - start_date).days)

        prev_data = self._generate_mock_data(platform, metrics, prev_start, prev_end, granularity)
        prev_summary = self._calculate_summary(prev_data, metrics)

        curr_summary = self._calculate_summary(
            self._generate_mock_data(platform, metrics, start_date, end_date, granularity),
            metrics
        )

        comparison = {}
        for metric in metrics:
            curr_total = curr_summary.get(f"total_{metric}", 0)
            prev_total = prev_summary.get(f"total_{metric}", 1)
            change = ((curr_total - prev_total) / prev_total) * 100 if prev_total > 0 else 0
            comparison[metric] = {
                "current": curr_total,
                "previous": prev_total,
                "change_percent": round(change, 1),
                "trend": "up" if change > 0 else "down" if change < 0 else "flat"
            }
        return comparison

    def _generate_insights(self, summary: Dict, comparison: Dict) -> List[str]:
        """Generate key insights."""
        insights = []

        # Top performing metric
        metric_changes = {k: v["change_percent"] for k, v in comparison.items()}
        if metric_changes:
            best = max(metric_changes, key=metric_changes.get)
            worst = min(metric_changes, key=metric_changes.get)
            insights.append(f"{best} had the highest growth at {comparison[best]['change_percent']:.1f}%")
            if comparison[worst]["change_percent"] < 0:
                insights.append(f"{worst} declined by {abs(comparison[worst]['change_percent']):.1f}%")

        # Engagement rate insight
        if "total_engagement" in summary and "total_reach" in summary:
            rate = (summary["total_engagement"] / summary["total_reach"]) * 100 if summary["total_reach"] > 0 else 0
            insights.append(f"Overall engagement rate: {rate:.2f}%")

        # Follower growth
        if "total_followers" in comparison:
            growth = comparison["followers"]["change_percent"]
            if growth > 5:
                insights.append(f"Strong follower growth of {growth:.1f}%")
            elif growth < -2:
                insights.append(f"Follower decline of {abs(growth):.1f}% - investigate")

        return insights

    def _generate_recommendations(self, summary: Dict, comparison: Dict) -> List[str]:
        """Generate actionable recommendations."""
        recs = []

        for metric, data in comparison.items():
            if data["trend"] == "down" and data["change_percent"] < -10:
                recs.append(f"Address declining {metric}: down {abs(data['change_percent']):.1f}%")
            elif data["trend"] == "up" and data["change_percent"] > 20:
                recs.append(f"Double down on {metric} strategy: up {data['change_percent']:.1f}%")

        # Engagement rate check
        if "total_engagement" in summary and "total_reach" in summary:
            rate = (summary["total_engagement"] / summary["total_reach"]) * 100 if summary["total_reach"] > 0 else 0
            if rate < 1.0:
                recs.append("Engagement rate below 1% - consider more interactive content")

        # Posting frequency
        if "total_impressions" in summary and summary["total_impressions"] < 10000:
            recs.append("Low impressions - increase posting frequency or boost posts")

        return recs[:5]  # Limit to 5

    def generate_report(self, report_type: str,
                        platforms: List[str] = None,
                        date_range: str = "last 90 days",
                        include_visualizations: bool = True,
                        output_path: str = None) -> Dict[str, Any]:
        """Generate analytics report."""
        platforms = platforms or ["instagram", "twitter", "linkedin", "facebook"]

        report_data = {
            "report_type": report_type,
            "date_range": date_range,
            "platforms_covered": platforms,
            "generated_at": datetime.now().isoformat(),
            "metrics_included": ["engagement", "reach", "impressions", "followers", "clicks"],
            "includes_visualizations": include_visualizations,
            "platform_data": {}
        }

        for platform in platforms:
            report_data["platform_data"][platform] = self.analyze(
                platform=platform,
                date_range=date_range
            )

        if output_path:
            # In real implementation, would generate PDF/Excel
            report_data["file_path"] = output_path
            report_data["format"] = "pdf" if output_path.endswith(".pdf") else "excel"

        return report_data