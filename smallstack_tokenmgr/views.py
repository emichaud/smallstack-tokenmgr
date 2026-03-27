"""Views for the Token Manager package."""

from __future__ import annotations

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views import View
from django.views.generic import FormView, TemplateView

from apps.smallstack.crud import Action, CRUDView
from apps.smallstack.models import APIToken

from .forms import TokenCreateForm, _STAFF_ACCESS_LEVELS, _ALL_ACCESS_LEVELS
from .mixins import StaffRequiredMixin
from .stats import get_overview_stats, get_usage_stats


# ---------------------------------------------------------------------------
# CRUDView for list + detail
# ---------------------------------------------------------------------------


class TokenCRUDView(CRUDView):
    model = APIToken
    actions = [Action.LIST, Action.DETAIL]
    mixins = [StaffRequiredMixin]
    url_base = "token"
    namespace = "tokenmgr"
    list_fields = [
        "name", "prefix", "user", "token_type", "access_level",
        "is_active", "request_count", "last_used_at", "created_at",
    ]
    detail_fields = [
        "name", "description", "prefix", "user", "token_type", "access_level",
        "is_active", "expires_at", "revoked_at", "request_count",
        "last_used_at", "created_at",
    ]
    search_fields = ["name", "prefix"]
    filter_fields = ["is_active", "user", "token_type", "access_level"]
    paginate_by = 20
    link_field = "name"

    @classmethod
    def _get_template_names(cls, suffix):
        """Use package templates."""
        if suffix == "list":
            return ["tokenmgr/crud/apitoken_list.html"]
        if suffix == "detail":
            return ["tokenmgr/crud/apitoken_detail.html"]
        return super()._get_template_names(suffix)

    @classmethod
    def get_list_queryset(cls, qs, request):
        return qs.select_related("user")

    @classmethod
    def _make_view(cls, base_class):
        view_class = super()._make_view(base_class)
        from apps.smallstack.crud import _CRUDListBase, _CRUDDetailBase

        if base_class is _CRUDListBase:
            original_get_context = view_class.get_context_data

            def get_context_data(self, **kwargs):
                context = original_get_context(self, **kwargs)
                context["overview_stats"] = get_overview_stats()
                return context

            view_class.get_context_data = get_context_data

        elif base_class is _CRUDDetailBase:
            original_get_context = view_class.get_context_data

            def get_context_data(self, **kwargs):
                context = original_get_context(self, **kwargs)
                context["token_stats"] = get_usage_stats(self.object, hours=24)
                context["selected_hours"] = 24
                return context

            view_class.get_context_data = get_context_data

        return view_class


# ---------------------------------------------------------------------------
# Custom views
# ---------------------------------------------------------------------------


class TokenCreateView(StaffRequiredMixin, FormView):
    template_name = "tokenmgr/token_create.html"
    form_class = TokenCreateForm

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Pre-select current user
        form.fields["user"].initial = self.request.user.pk
        # Filter access_level choices based on user role
        if not self.request.user.is_superuser:
            form.fields["access_level"].choices = _STAFF_ACCESS_LEVELS
        else:
            form.fields["access_level"].choices = _ALL_ACCESS_LEVELS
        return form

    def form_valid(self, form):
        token, raw_key = APIToken.create_token(
            user=form.cleaned_data["user"],
            name=form.cleaned_data["name"],
            description=form.cleaned_data.get("description", ""),
            expires_at=form.cleaned_data.get("expires_at"),
            token_type="manual",
            access_level=form.cleaned_data["access_level"],
        )
        self.request.session["_tokenmgr_reveal_key"] = raw_key
        return redirect(reverse("tokenmgr:token-reveal", kwargs={"pk": token.pk}))


class TokenRevealView(StaffRequiredMixin, TemplateView):
    template_name = "tokenmgr/token_reveal.html"

    def get(self, request, pk):
        token = get_object_or_404(APIToken, pk=pk)
        raw_key = request.session.pop("_tokenmgr_reveal_key", None)
        if not raw_key:
            messages.warning(request, "Token key is no longer available. It can only be shown once.")
            return redirect(reverse("tokenmgr:token-list"))
        context = self.get_context_data(token=token, raw_key=raw_key)
        return self.render_to_response(context)


class TokenRevokeView(StaffRequiredMixin, View):
    def post(self, request, pk):
        token = get_object_or_404(APIToken, pk=pk)
        token.revoke()
        messages.success(request, f'Token "{token.name}" has been revoked.')
        return redirect(reverse("tokenmgr:token-list"))


class TokenStatsView(StaffRequiredMixin, TemplateView):
    template_name = "tokenmgr/includes/stats_cards.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        token = get_object_or_404(APIToken, pk=self.kwargs["pk"])
        hours = int(self.request.GET.get("hours", 24))
        context["token"] = token
        context["stats"] = get_usage_stats(token, hours=hours)
        context["selected_hours"] = hours
        return context
