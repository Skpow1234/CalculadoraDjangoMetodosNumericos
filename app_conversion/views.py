from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from numerical_methods.Calculadora import Calculadora
from .forms import IEEE32BitsForm, IEEE64BitsForm, NumeroConversionForm

objCalculadora = Calculadora()


def _page(titulo, secundaria, form=None, extra=None):
    data = {
        'titulo': titulo,
        'paginaPrincipal': 'Conversion',
        'paginaSecundaria': secundaria,
        'form': form,
    }
    if extra:
        data.update(extra)
    return data


@require_GET
def vista_conversion(request):
    return render(request, 'conversion/conversion.html', {
        'titulo': 'Conversion',
        'paginaPrincipal': 'Conversion',
    })


@require_GET
def vista_conversion_binario(request):
    return render(request, 'conversion/binario.html', _page('Sistema Binario', 'Sistema Binario', NumeroConversionForm()))


@require_GET
def vista_conversion_octal(request):
    return render(request, 'conversion/octal.html', _page('Octal', 'Octal', NumeroConversionForm()))


@require_GET
def vista_conversion_decimal(request):
    return render(request, 'conversion/decimal.html', _page('Decimal', 'Decimal', NumeroConversionForm()))


@require_GET
def vista_conversion_hexadecimal(request):
    return render(request, 'conversion/hexadecimal.html', _page('Hexadecimal', 'Hexadecimal', NumeroConversionForm()))


@require_GET
def vista_conversion_ieee754(request):
    return render(request, 'conversion/ieee754.html', _page('Estandar IEEE754', 'Estandar IEEE754', NumeroConversionForm()))


def _convert_base_view(request, template, titulo, secundaria, base_actual, mapping):
    form = NumeroConversionForm(bind_post(request.POST, NumeroConversionForm.HTML_MAP))
    if not form.is_valid():
        return render(request, template, _page(titulo, secundaria, form, {'error': form_errors_message(form)}))
    numero = form.cleaned_data['numero']
    try:
        resultado = {
            label: objCalculadora.convertir_bases(numero, base_actual, base_nueva)
            for label, base_nueva in mapping.items()
        }
    except (TypeError, ValueError) as exc:
        return render(request, template, _page(titulo, secundaria, form, {'error': str(exc), 'numero': numero}))
    return render(request, template, {
        'titulo': titulo,
        'paginaPrincipal': 'Conversion',
        'paginaSecundaria': secundaria,
        'existeResultado': True,
        'existeTabla': False,
        'existeGrafico': False,
        'existeTeoria': True,
        'numero': numero,
        'resultado': resultado,
        'form': form,
    })


@require_POST
def mostrar_calculo_binario(request):
    return _convert_base_view(
        request,
        'conversion/binario.html',
        'Sistema Binario',
        'Sistema Binario',
        2,
        {'Octal': 8, 'Decimal': 10, 'Hexadecimal': 16},
    )


@require_POST
def mostrar_calculo_octal(request):
    return _convert_base_view(
        request,
        'conversion/octal.html',
        'Sistema Octal',
        'Sistema Octal',
        8,
        {'Binario': 2, 'Decimal': 10, 'Hexadecimal': 16},
    )


@require_POST
def mostrar_calculo_decimal(request):
    return _convert_base_view(
        request,
        'conversion/decimal.html',
        'Sistema Decimal',
        'Sistema Decimal',
        10,
        {'Binario': 2, 'Octal': 8, 'Hexadecimal': 16},
    )


@require_POST
def mostrar_calculo_hexadecimal(request):
    return _convert_base_view(
        request,
        'conversion/hexadecimal.html',
        'Sistema Hexadecimal',
        'Sistema Hexadecimal',
        16,
        {'Binario': 2, 'Octal': 8, 'Decimal': 10},
    )


@require_POST
def mostrar_calculo_ieee754(request):
    form = NumeroConversionForm(bind_post(request.POST, NumeroConversionForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'conversion/ieee754.html',
            _page('Estandar IEEE754', 'Estandar IEEE754', form, {'error': form_errors_message(form)}),
        )
    numero = form.cleaned_data['numero']
    try:
        resultado32 = objCalculadora.convertir_bases(numero, 10, 75432)
        resultado64 = objCalculadora.convertir_bases(numero, 10, 75464)
    except (TypeError, ValueError) as exc:
        return render(
            request,
            'conversion/ieee754.html',
            _page('Estandar IEEE754', 'Estandar IEEE754', form, {'error': str(exc), 'numero': numero}),
        )
    return render(request, 'conversion/ieee754.html', {
        'titulo': 'Estandar IEEE754',
        'paginaPrincipal': 'Conversion',
        'paginaSecundaria': 'Estandar IEEE754',
        'existeResultado': True,
        'existeTabla': False,
        'existeGrafico': False,
        'existeTeoria': True,
        'numero': numero,
        'resultado32Bits': {
            'Signo': resultado32[0],
            'Exponente': resultado32[1],
            'Mantisa': resultado32[2],
        },
        'resultado64Bits': {
            'Signo': resultado64[0],
            'Exponente': resultado64[1],
            'Mantisa': resultado64[2],
        },
        'form': form,
    })


@require_POST
def mostrar_calculo_ieee754_32Bits_a_decimal(request):
    form = IEEE32BitsForm(bind_post(request.POST, IEEE32BitsForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'conversion/ieee754.html',
            _page('Estandar IEEE754', 'Estandar IEEE754', form, {'error': form_errors_message(form)}),
        )
    signo = form.cleaned_data['signo']
    exponente = form.cleaned_data['exponente']
    mantisa = form.cleaned_data['mantisa']
    try:
        numero = objCalculadora.ieee754_a_decimal(signo, exponente, mantisa, 32)
        resultado64 = objCalculadora.convertir_bases(numero, 10, 75464)
    except (TypeError, ValueError) as exc:
        return render(
            request,
            'conversion/ieee754.html',
            _page('Estandar IEEE754', 'Estandar IEEE754', form, {'error': str(exc)}),
        )
    return render(request, 'conversion/ieee754.html', {
        'titulo': 'Estandar IEEE754',
        'paginaPrincipal': 'Conversion',
        'paginaSecundaria': 'Estandar IEEE754',
        'existeResultado': True,
        'existeTabla': False,
        'existeGrafico': False,
        'existeTeoria': True,
        'numero': numero,
        'resultado32Bits': {'Signo': signo, 'Exponente': exponente, 'Mantisa': mantisa},
        'resultado64Bits': {
            'Signo': resultado64[0],
            'Exponente': resultado64[1],
            'Mantisa': resultado64[2],
        },
        'form': form,
    })


@require_POST
def mostrar_calculo_ieee754_64Bits_a_decimal(request):
    form = IEEE64BitsForm(bind_post(request.POST, IEEE64BitsForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'conversion/ieee754.html',
            _page('Estandar IEEE754', 'Estandar IEEE754', form, {'error': form_errors_message(form)}),
        )
    signo = form.cleaned_data['signo']
    exponente = form.cleaned_data['exponente']
    mantisa = form.cleaned_data['mantisa']
    try:
        numero = objCalculadora.ieee754_a_decimal(signo, exponente, mantisa, 64)
        resultado32 = objCalculadora.convertir_bases(numero, 10, 75432)
    except (TypeError, ValueError) as exc:
        return render(
            request,
            'conversion/ieee754.html',
            _page('Estandar IEEE754', 'Estandar IEEE754', form, {'error': str(exc)}),
        )
    return render(request, 'conversion/ieee754.html', {
        'titulo': 'Estandar IEEE754',
        'paginaPrincipal': 'Conversion',
        'paginaSecundaria': 'Estandar IEEE754',
        'existeResultado': True,
        'existeTabla': False,
        'existeGrafico': False,
        'existeTeoria': True,
        'numero': numero,
        'resultado32Bits': {
            'Signo': resultado32[0],
            'Exponente': resultado32[1],
            'Mantisa': resultado32[2],
        },
        'resultado64Bits': {'Signo': signo, 'Exponente': exponente, 'Mantisa': mantisa},
        'form': form,
    })
