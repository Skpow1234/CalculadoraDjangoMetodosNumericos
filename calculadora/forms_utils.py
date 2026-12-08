"""Helpers for binding hyphenated HTML field names to Django forms."""

from django.http import QueryDict


def bind_post(post, mapping):
    """
    Copy request.POST and remap HTML names to form field names.

    mapping: dict[html_name, form_field_name]
    """
    data = post.copy()
    for html_name, field_name in mapping.items():
        if html_name in post and field_name not in data:
            data[field_name] = post.get(html_name)
    return data


def form_errors_message(form):
    messages = []
    for field, errors in form.errors.items():
        for error in errors:
            messages.append(f"{field}: {error}")
    return "; ".join(messages)
