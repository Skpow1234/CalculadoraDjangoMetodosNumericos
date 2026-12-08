# Calcul8 — Calculadora Django de Métodos Numéricos

Aplicación web en **Django** para métodos numéricos: conversiones, raíces, derivadas, integrales, matrices, evaluación y graficado.

> Proyecto académico — Universidad de San Buenaventura, Cali (USB Cali).

---

## Stack actual

| Tecnología | Versión |
|---|---|
| Python | 3.14 |
| Django | 6.1.4 |
| NumPy | 2.5.5 |
| SciPy | 1.18.1 |
| SymPy | 1.14.0 |
| Matplotlib | 3.11.2 |
| Pillow | 13.0.0 |
| Contenedor | Podman |

Las dependencias se instalan **dentro de la imagen Podman** (`Containerfile`). Ya no se usa `requirements.txt` / `requerimientos.txt`.

---

## Requisitos previos

- [Podman](https://podman.io/) 4+ (probado con 6.x)
- Opcional: `podman compose` / `podman-compose` para el archivo `compose.yaml`

---

## Ejecución con Podman

### Opción rápida (build + run)

```bash
podman build -t calcul8-metodos-numericos -f Containerfile .
podman run --rm -p 8000:8000 calcul8-metodos-numericos
```

La imagen usa **gunicorn** (WSGI de producción) en el puerto 8000.

Abrir: <http://127.0.0.1:8000/>

Ejecutar tests dentro del contenedor:

```bash
podman run --rm calcul8-metodos-numericos python manage.py test --verbosity=1
```

### Con Compose

```bash
podman compose up --build
# o, según tu instalación:
podman-compose up --build
```

Variables útiles:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG` (`1` / `0`)
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CSRF_TRUSTED_ORIGINS`

---

## Estructura relevante

```
├── Containerfile            # Imagen Podman + dependencias
├── compose.yaml             # Orquestación local
├── .containerignore
├── manage.py
├── calculadora/             # Settings / URLs del proyecto
├── numerical_methods/       # Núcleo de cálculo (antes static/lib)
├── app_*/ y graficador/     # Apps Django
├── templates/
└── static/                  # CSS, JS, Font Awesome (sin código Python)
```

---

## Módulos disponibles

- Evaluador de `f(x)`
- Conversión de bases e IEEE 754
- Raíces: Bisección, Falsa Posición, Newton-Raphson, Secante, polinomios
- Derivadas numéricas y simbólicas
- Integrales: rectángulos, trapecios, Simpson 1/3 y 3/8, Monte Carlo
- Matrices: operaciones, LU, Gauss-Jordan, ajuste de curvas
- Graficador

---

## Mejoras aplicadas en esta revisión

- Dependencias y Python gestionados con **Podman** (stack actualizado a finales de 2026)
- Biblioteca numérica movida de `static/lib/` a `numerical_methods/`
- Evaluación de expresiones segura vía AST (sin `eval` libre)
- Gráficos en base64 por request (sin archivo compartido `grafico.png`)
- Estado de matrices por sesión (sin globals compartidos entre usuarios)
- Settings leen secretos/hosts desde variables de entorno
- Corrección de bugs: `octal_a_hexadecimal`, elevación matricial `n=0`, side-effects al importar `Integral`, vista hexadecimal duplicada

---

## Notas de seguridad

Antes de exponer en producción:

1. Define `DJANGO_SECRET_KEY` fuerte y `DJANGO_DEBUG=0`
2. Restringe `DJANGO_ALLOWED_HOSTS`
3. Usa un WSGI/ASGI real (gunicorn/uvicorn) detrás de un reverse proxy
4. Considera límites de tamaño/complejidad en expresiones y matrices

---

**Repositorio**: <https://github.com/Skpow1234/CalculadoraDjangoMetodosNumericos>
