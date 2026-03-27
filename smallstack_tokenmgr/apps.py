"""Token Manager app configuration."""

from django.apps import AppConfig


class TokenMgrConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "smallstack_tokenmgr"
    label = "tokenmgr"
    verbose_name = "API Token Manager"

    def ready(self):
        try:
            from apps.smallstack.navigation import nav
        except ImportError:
            return

        icon = (
            '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor">'
            '<path d="M12.65 10a6 6 0 1 1-1.3 0H2v2h3v3h2v-3h3.35z'
            "M17 13a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"
            '"/></svg>'
        )
        nav.register(
            section="admin",
            label="API Tokens",
            url_name="tokenmgr:token-list",
            icon_svg=icon,
            staff_required=True,
            order=15,
        )
