# syntax=docker/dockerfile:1
# Multi-stage Calcul8 image: build deps discarded in runtime stage

FROM docker.io/library/python:3.14.10-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /build

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        gcc \
        gfortran \
        libfreetype6-dev \
        libpng-dev \
        pkg-config \
    && rm -rf /var/lib/apt/lists/*

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

RUN python -m pip install --upgrade pip \
    && python -m pip install \
        "Django==6.1.4" \
        "numpy==2.5.5" \
        "scipy==1.18.1" \
        "sympy==1.14.0" \
        "matplotlib==3.11.2" \
        "Pillow==13.0.0" \
        "mpmath==1.3.0" \
        "gunicorn==27.0.1" \
        "whitenoise==6.12.0" \
        "coverage==7.13.0" \
        "ruff==0.14.7" \
        "mypy==1.19.0"

COPY . /build/app
WORKDIR /build/app
RUN mkdir -p media staticfiles \
    && python manage.py collectstatic --noinput \
    && python manage.py migrate --noinput


FROM docker.io/library/python:3.14.10-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg \
    PATH="/opt/venv/bin:$PATH" \
    DJANGO_DEBUG=0 \
    DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0 \
    DJANGO_CSRF_TRUSTED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000

RUN apt-get update \
    && apt-get install -y --no-install-recommends libfreetype6 curl \
    && (apt-get install -y --no-install-recommends libpng16-16t64 \
        || apt-get install -y --no-install-recommends libpng16-16) \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 10001 --shell /usr/sbin/nologin appuser

COPY --from=builder /opt/venv /opt/venv
COPY --from=builder /build/app /app
WORKDIR /app

RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD curl -fsS http://127.0.0.1:8000/healthz/ || exit 1

CMD ["gunicorn", "calculadora.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--timeout", "120"]
