from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from numerical_methods.Calculadora import Calculadora
from numerical_methods.Utilidad import Utilidad
from .forms import DerivadaNumericaForm, DerivadaSimbolicaForm

objCalculadora = Calculadora()


@require_GET
def vista_derivadas(request):
    return render(request, 'derivadas/derivadas.html', {
        'titulo': 'Derivadas',
        'paginaPrincipal': 'Derivadas',
    })


@require_GET
def vista_derivada_numerica(request):
    return render(request, 'derivadas/derivada_numerica.html', {
        'titulo': 'Derivada numerica',
        'paginaPrincipal': 'Derivadas',
        'paginaSecundaria': 'Derivada numerica',
        'form': DerivadaNumericaForm(),
    })


@require_GET
def vista_derivada_simbolica(request):
    return render(request, 'derivadas/derivada_simbolica.html', {
        'titulo': 'Derivada simbolica',
        'paginaPrincipal': 'Derivadas',
        'paginaSecundaria': 'Derivada simbolica',
        'form': DerivadaSimbolicaForm(),
    })


@require_POST
def mostrar_calculo_derivada_numerica(request):
    form = DerivadaNumericaForm(bind_post(request.POST, DerivadaNumericaForm.HTML_MAP))
    context = {
        'titulo': 'Derivada Numerica',
        'paginaPrincipal': 'Derivadas',
        'paginaSecundaria': 'Derivada Numerica',
        'form': form,
    }
    if not form.is_valid():
        context['error'] = form_errors_message(form)
        return render(request, 'derivadas/derivada_numerica.html', context)
    funcion = form.cleaned_data['funcion']
    orden = form.cleaned_data['orden_derivada']
    numero = form.cleaned_data['numero']
    try:
        resultado = objCalculadora.calcular_derivada_numerica(funcion, float(numero), int(orden))
        grafico_base64 = None
        if resultado is not None:
            simbolica = objCalculadora.calcular_derivada_simbolica(funcion, int(orden))
            grafico_base64 = Calculadora.generar_grafico(simbolica)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        context.update({'funcion': funcion, 'ordenDerivada': orden, 'numero': numero, 'error': str(exc)})
        return render(request, 'derivadas/derivada_numerica.html', context)
    context.update({
        'existeResultado': resultado is not None,
        'existeTabla': False,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'resultado': resultado,
        'funcion': funcion,
        'ordenDerivada': orden,
        'numero': numero,
    })
    return render(request, 'derivadas/derivada_numerica.html', context)


@require_POST
def mostrar_calculo_derivada_simbolica(request):
    form = DerivadaSimbolicaForm(bind_post(request.POST, DerivadaSimbolicaForm.HTML_MAP))
    context = {
        'titulo': 'Derivada Simbolica',
        'paginaPrincipal': 'Derivadas',
        'paginaSecundaria': 'Derivada Simbolica',
        'form': form,
    }
    if not form.is_valid():
        context['error'] = form_errors_message(form)
        return render(request, 'derivadas/derivada_simbolica.html', context)
    funcion = form.cleaned_data['funcion']
    orden = form.cleaned_data['orden_derivada']
    try:
        resultado = objCalculadora.calcular_derivada_simbolica(funcion, int(orden))
        grafico_base64 = Calculadora.generar_grafico(resultado) if resultado is not None else None
        resultado_mostrar = Utilidad.quitar_espacios(Utilidad.regular_expresion(resultado)) if resultado else None
    except (TypeError, ValueError) as exc:
        context.update({'funcion': funcion, 'ordenDerivada': orden, 'error': str(exc)})
        return render(request, 'derivadas/derivada_simbolica.html', context)
    context.update({
        'existeResultado': resultado is not None,
        'existeTabla': False,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'resultado': resultado_mostrar,
        'funcion': funcion,
        'ordenDerivada': orden,
    })
    return render(request, 'derivadas/derivada_simbolica.html', context)
