"""Usage statistics for API tokens."""

from __future__ import annotations

from django.db.models import Avg, Count, Q
from django.utils import timezone


def get_usage_stats(token, hours: int = 24) -> dict:
    """Get usage statistics for a single token over the given time window."""
    cutoff = timezone.now() - timezone.timedelta(hours=hours)
    logs = token.request_logs.filter(timestamp__gte=cutoff)

    total = logs.count()
    status_breakdown = {}
    if total > 0:
        rows = logs.values("status_code").annotate(count=Count("id")).order_by("status_code")
        for row in rows:
            status_breakdown[row["status_code"]] = row["count"]

    avg_response = logs.aggregate(avg=Avg("response_time_ms"))["avg"]

    return {
        "total_requests": total,
        "status_breakdown": status_breakdown,
        "avg_response_time_ms": round(avg_response, 1) if avg_response else 0,
        "hours": hours,
    }


def get_overview_stats() -> dict:
    """Summary stats for the token list page."""
    from apps.smallstack.models import APIToken

    cutoff_24h = timezone.now() - timezone.timedelta(hours=24)

    total = APIToken.objects.count()
    active = APIToken.objects.filter(is_active=True).count()

    # 24h request volume across all tokens
    try:
        from apps.activity.models import RequestLog

        volume_24h = RequestLog.objects.filter(
            api_token__isnull=False,
            timestamp__gte=cutoff_24h,
        ).count()
    except Exception:
        volume_24h = 0

    return {
        "total_tokens": total,
        "active_tokens": active,
        "volume_24h": volume_24h,
    }
