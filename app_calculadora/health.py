from django.http import JsonResponse
from django.db import connection


def healthcheck(request):
    db_ok = True
    try:
        connection.ensure_connection()
    except Exception:
        db_ok = False
    payload = {
        'status': 'ok' if db_ok else 'degraded',
        'database': 'up' if db_ok else 'down',
    }
    return JsonResponse(payload, status=200 if db_ok else 503)
