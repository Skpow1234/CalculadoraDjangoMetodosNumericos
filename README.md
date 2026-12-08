# Calcul8 — Calculadora Django de Métodos Numéricos

Aplicación web en **Django** para métodos numéricos: conversiones, raíces, derivadas, integrales, matrices, evaluación y graficado.

> Proyecto académico — Universidad de San Buenaventura, Cali (USB Cali).

---

## Stack actual

| Tecnología | Versión |
|---|---|
| Python | 3.14.10 |
| Django | 6.1.4 |
| NumPy / SciPy / SymPy | 2.5.5 / 1.18.1 / 1.14.0 |
| Matplotlib / Pillow | 3.11.2 / 13.0.0 |
| Gunicorn / WhiteNoise | 27.0.1 / 6.12.0 |
| Contenedor | Podman (multi-stage, non-root) |

Las dependencias se instalan **dentro de la imagen** (`Containerfile`). No hay `requirements.txt`.

---

## Ejecución con Podman

```bash
podman build --format docker -t calcul8-metodos-numericos -f Containerfile .
podman run --rm -p 8000:8000 calcul8-metodos-numericos
```

(`--format docker` preserves the image `HEALTHCHECK`; Compose also defines its own healthcheck.)

Abrir: <http://127.0.0.1:8000/> — health: <http://127.0.0.1:8000/healthz/>

### Compose (dev)

```bash
podman compose up --build
```

### Compose (producción)

```bash
export DJANGO_SECRET_KEY='cambia-esto'
podman compose --profile prod up --build web-prod
```

Variables: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` (`0`/`1`), `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS`.

---

## Tests y calidad

```bash
python manage.py test --verbosity=1
coverage run manage.py test && coverage report
ruff check .
mypy numerical_methods calculadora --ignore-missing-imports
```

CI (`.github/workflows/ci.yml`) corre tests + coverage en cada push/PR.

---

## Seguridad y arquitectura recientes

- SymPy acotado (`parse_expr` + AST gate, `global_dict={}`)
- Rate limits / timeouts en endpoints pesados
- Resultados tipados (`ComputationResult`) en raíces/derivadas/integrales
- Servicio de matrices fuera de las vistas
- Helpers compartidos de render (`calculadora/view_helpers.py`)
- WhiteNoise + `DEBUG=0` en imagen runtime
- Usuario no-root, imagen multi-stage
- Bootstrap 5 CDN + subset de iconos (sin árbol completo de Font Awesome)
- Errores de formulario visibles vía `partials/error_alert.html`

---

## Estructura

```
├── Containerfile / compose.yaml
├── .github/workflows/ci.yml
├── calculadora/          # settings, urls, helpers, rate limits
├── numerical_methods/    # núcleo de cálculo
├── app_*/ y graficador/  # apps Django
├── templates/ + static/
└── pyproject.toml        # ruff / mypy / coverage
```

**Repositorio**: <https://github.com/Skpow1234/CalculadoraDjangoMetodosNumericos>
