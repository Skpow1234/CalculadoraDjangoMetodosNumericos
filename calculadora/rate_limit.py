"""Simple in-process rate limiting and timeouts for heavy endpoints."""

from __future__ import annotations

import threading
import time
from collections import defaultdict, deque
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeout
from functools import wraps

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

_LOCK = threading.Lock()
_HITS: dict[str, deque[float]] = defaultdict(deque)
_EXECUTOR = ThreadPoolExecutor(max_workers=4)


def _client_key(request) -> str:
    forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if forwarded:
        return forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR', 'unknown')


def rate_limit(max_calls: int = 20, period_seconds: float = 60.0):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            key = f'{view_func.__module__}.{view_func.__name__}:{_client_key(request)}'
            now = time.monotonic()
            with _LOCK:
                bucket = _HITS[key]
                while bucket and now - bucket[0] > period_seconds:
                    bucket.popleft()
                if len(bucket) >= max_calls:
                    if request.headers.get('Accept', '').startswith('application/json'):
                        return JsonResponse(
                            {'error': 'Demasiadas solicitudes. Intenta de nuevo mas tarde.'},
                            status=429,
                        )
                    return HttpResponse(
                        'Demasiadas solicitudes. Intenta de nuevo mas tarde.',
                        status=429,
                        content_type='text/plain; charset=utf-8',
                    )
                bucket.append(now)
            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator


def run_with_timeout(fn, seconds: float, *args, **kwargs):
    """Run a pure computation with a hard timeout."""
    future = _EXECUTOR.submit(fn, *args, **kwargs)
    try:
        return future.result(timeout=seconds)
    except FuturesTimeout as exc:
        future.cancel()
        raise TimeoutError(f'La operacion excedio el tiempo limite ({seconds:.0f}s).') from exc


def with_timeout(seconds: float = 8.0, template: str | None = None, context_factory=None):
    """Deprecated wrapper kept for compatibility; prefer run_with_timeout on compute only."""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            try:
                return view_func(request, *args, **kwargs)
            except TimeoutError as exc:
                message = str(exc)
                if template:
                    ctx = context_factory(request) if context_factory else {'error': message, 'titulo': 'Timeout'}
                    ctx = dict(ctx)
                    ctx['error'] = message
                    return render(request, template, ctx, status=504)
                return HttpResponse(message, status=504, content_type='text/plain; charset=utf-8')

        return wrapper

    return decorator
