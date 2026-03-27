"""Context processors for smallstack-tokenmgr."""

from .conf import TOKENMGR_BASE_TEMPLATE


def tokenmgr_settings(request):
    """Add tokenmgr settings to template context."""
    return {
        "TOKENMGR_BASE_TEMPLATE": TOKENMGR_BASE_TEMPLATE,
    }
