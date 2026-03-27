"""Forms for Token Manager."""

from django import forms
from django.contrib.auth import get_user_model

from apps.smallstack.models import APIToken


def _apply_text_class(form):
    """Add vTextField CSS class to all text inputs and textareas."""
    for field in form.fields.values():
        if isinstance(field.widget, (forms.TextInput, forms.Textarea)):
            field.widget.attrs.setdefault("class", "vTextField")


# Choices available to non-superusers
_STAFF_ACCESS_LEVELS = [
    ("staff", "Staff"),
    ("readonly", "Readonly"),
]

# Full choices including auth (superuser only)
_ALL_ACCESS_LEVELS = [
    ("auth", "Auth"),
    ("staff", "Staff"),
    ("readonly", "Readonly"),
]


class TokenCreateForm(forms.Form):
    """Form to create a new API token."""

    user = forms.ModelChoiceField(
        queryset=get_user_model().objects.all(),
        required=True,
    )
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={"placeholder": "e.g. CI/CD Pipeline", "autofocus": True}),
    )
    description = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Optional description of what this token is used for"}),
    )
    access_level = forms.ChoiceField(
        choices=_ALL_ACCESS_LEVELS,
        initial="staff",
    )
    expires_at = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}),
        help_text="Leave blank for a token that never expires.",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_text_class(self)
