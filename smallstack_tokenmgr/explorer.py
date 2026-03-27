"""Explorer registration for APIToken (optional SmallStack integration)."""

try:
    from django.contrib import admin

    from apps.explorer.registry import explorer
    from apps.smallstack.models import APIToken

    class APITokenExplorerAdmin(admin.ModelAdmin):
        list_display = ["name", "prefix", "user", "is_active", "request_count", "created_at"]
        explorer_fields = ["name", "prefix", "user", "is_active", "request_count", "last_used_at", "created_at"]
        explorer_group = "System"
        explorer_readonly = True
        explorer_paginate_by = 20

    explorer.register(APIToken, APITokenExplorerAdmin)

except ImportError:
    pass  # Explorer app not available
