# Calcul8 — Podman image with pinned latest stack
FROM docker.io/library/python:3.14.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    MPLBACKEND=Agg \
    DJANGO_DEBUG=1 \
    DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0 \
    DJANGO_CSRF_TRUSTED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        gcc \
        gfortran \
        libfreetype6-dev \
        libpng-dev \
        pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Latest compatible scientific / web stack (as of Dec 2026)
RUN python -m pip install --upgrade pip \
    && python -m pip install \
        "Django==6.1.4" \
        "numpy==2.5.5" \
        "scipy==1.18.1" \
        "sympy==1.14.0" \
        "matplotlib==3.11.2" \
        "Pillow==13.0.0" \
        "mpmath==1.3.0" \
        "gunicorn==27.0.1"

COPY . /app

RUN mkdir -p /app/media /app/staticfiles \
    && python manage.py collectstatic --noinput \
    && python manage.py migrate --noinput

EXPOSE 8000

CMD ["gunicorn", "calculadora.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--timeout", "120"]
