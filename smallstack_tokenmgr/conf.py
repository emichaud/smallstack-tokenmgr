"""Package-level settings with sensible defaults."""

from django.conf import settings

TOKENMGR_BASE_TEMPLATE = getattr(settings, "TOKENMGR_BASE_TEMPLATE", "base.html")
TOKENMGR_STAFF_REQUIRED = getattr(settings, "TOKENMGR_STAFF_REQUIRED", True)
