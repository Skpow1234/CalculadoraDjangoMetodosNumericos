"""Shared rendering helpers for calculation views."""

from __future__ import annotations

from django.shortcuts import render


def page_context(titulo, pagina_principal, pagina_secundaria=None, form=None, **extra):
    data = {
        'titulo': titulo,
        'paginaPrincipal': pagina_principal,
        'form': form,
        'error': extra.pop('error', None),
    }
    if pagina_secundaria is not None:
        data['paginaSecundaria'] = pagina_secundaria
    data.update(extra)
    return data


def render_page(request, template, titulo, pagina_principal, pagina_secundaria=None, form=None, **extra):
    return render(
        request,
        template,
        page_context(titulo, pagina_principal, pagina_secundaria, form, **extra),
    )


def render_result(
    request,
    template,
    *,
    titulo,
    pagina_principal,
    pagina_secundaria=None,
    form=None,
    existe_resultado=False,
    existe_tabla=False,
    existe_grafico=False,
    existe_teoria=True,
    grafico_base64=None,
    error=None,
    **extra,
):
    context = page_context(
        titulo,
        pagina_principal,
        pagina_secundaria,
        form,
        error=error,
        existeResultado=existe_resultado,
        existeTabla=existe_tabla,
        existeGrafico=existe_grafico,
        existeTeoria=existe_teoria,
        graficoBase64=grafico_base64,
        **extra,
    )
    return render(request, template, context)
