from django.shortcuts import render
from numerical_methods.Calculadora import Calculadora

objCalculadora = Calculadora()


def vista_integrales(request):
    diccionario = {
        'titulo': "Integrales",
        'paginaPrincipal': "Integrales"
    }
    return render(request, 'integrales/integrales.html', context=diccionario)


def vista_integracion_numerica_rectangulos(request):
    diccionario = {
        'titulo': "Integracion por rectangulos",
        'paginaPrincipal': "Integrales",
        'paginaSecundaria': "Integracion por rectangulos"
    }
    return render(request, 'integrales/rectangulos.html', context=diccionario)


def vista_integracion_numerica_trapecios(request):
    diccionario = {
        'titulo': "Integracion por trapecios",
        'paginaPrincipal': "Integrales",
        'paginaSecundaria': "Integracion por trapecios"
    }
    return render(request, 'integrales/trapecios.html', context=diccionario)


def vista_integracion_numerica_simpson1_3(request):
    diccionario = {
        'titulo': "Integracion por Simpson 1/3",
        'paginaPrincipal': "Integrales",
        'paginaSecundaria': "Integracion por Simpson 1/3"
    }
    return render(request, 'integrales/simpson1_3.html', context=diccionario)


def vista_integracion_numerica_simpson3_8(request):
    diccionario = {
        'titulo': "Integracion por Simpson 3/8",
        'paginaPrincipal': "Integrales",
        'paginaSecundaria': "Integracion por Simpson 3/8"
    }
    return render(request, 'integrales/simpson3_8.html', context=diccionario)


def vista_integracion_numerica_montecarlo(request):
    diccionario = {
        'titulo': "Integracion por Montecarlo",
        'paginaPrincipal': "Integrales",
        'paginaSecundaria': "Integracion por Montecarlo"
    }
    return render(request, 'integrales/montecarlo.html', context=diccionario)


def _contexto_integral(titulo, pagina_secundaria, funcion, extremo_izquierdo, extremo_derecho,
                       cantidad, resultado, grafico_base64, cantidad_key='cantidadDivisiones'):
    return {
        'titulo': titulo,
        'paginaPrincipal': "Integrales",
        'paginaSecundaria': pagina_secundaria,
        'existeResultado': resultado is not None,
        'existeTabla': False,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'resultado': resultado,
        'funcion': funcion,
        'extremoIzquierdo': extremo_izquierdo,
        'extremoDerecho': extremo_derecho,
        cantidad_key: cantidad,
    }


def mostrar_calculo_integracion_numerica_rectangulos(request):
    funcion = request.POST['entrada-funcion']
    extremo_izquierdo = float(request.POST['entrada-extremo-izquierdo'])
    extremo_derecho = float(request.POST['entrada-extremo-derecho'])
    cantidad_divisiones = int(request.POST['entrada-cantidad-divisiones'])
    resultado = {
        'Extremo izquierdo': objCalculadora.calcular_integral_numerica(
            "izq", funcion, extremo_izquierdo, extremo_derecho, cantidad_divisiones),
        'Punto medio': objCalculadora.calcular_integral_numerica(
            "med", funcion, extremo_izquierdo, extremo_derecho, cantidad_divisiones),
        'Extremo derecho': objCalculadora.calcular_integral_numerica(
            "der", funcion, extremo_izquierdo, extremo_derecho, cantidad_divisiones),
    }
    grafico_base64 = Calculadora.generar_grafico(funcion, extremo_izquierdo, extremo_derecho)
    return render(
        request,
        'integrales/rectangulos.html',
        context=_contexto_integral(
            "Integracion por rectangulos",
            "Integracion por rectangulos",
            funcion,
            extremo_izquierdo,
            extremo_derecho,
            cantidad_divisiones,
            resultado,
            grafico_base64,
        ),
    )


def mostrar_calculo_integracion_numerica_trapecios(request):
    funcion = request.POST['entrada-funcion']
    extremo_izquierdo = float(request.POST['entrada-extremo-izquierdo'])
    extremo_derecho = float(request.POST['entrada-extremo-derecho'])
    cantidad_divisiones = int(request.POST['entrada-cantidad-divisiones'])
    resultado = objCalculadora.calcular_integral_numerica(
        "trapecios", funcion, extremo_izquierdo, extremo_derecho, cantidad_divisiones)
    grafico_base64 = Calculadora.generar_grafico(funcion, extremo_izquierdo, extremo_derecho)
    return render(
        request,
        'integrales/trapecios.html',
        context=_contexto_integral(
            "Integracion por trapecios",
            "Integracion por trapecios",
            funcion,
            extremo_izquierdo,
            extremo_derecho,
            cantidad_divisiones,
            resultado,
            grafico_base64,
        ),
    )


def mostrar_calculo_integracion_numerica_simpson1_3(request):
    funcion = request.POST['entrada-funcion']
    extremo_izquierdo = float(request.POST['entrada-extremo-izquierdo'])
    extremo_derecho = float(request.POST['entrada-extremo-derecho'])
    cantidad_divisiones = int(request.POST['entrada-cantidad-divisiones'])
    resultado = objCalculadora.calcular_integral_numerica(
        "simpson 1/3", funcion, extremo_izquierdo, extremo_derecho, cantidad_divisiones)
    grafico_base64 = Calculadora.generar_grafico(funcion, extremo_izquierdo, extremo_derecho)
    return render(
        request,
        'integrales/simpson1_3.html',
        context=_contexto_integral(
            "Integracion por Simpson 1/3",
            "Integracion por Simpson 1/3",
            funcion,
            extremo_izquierdo,
            extremo_derecho,
            cantidad_divisiones,
            resultado,
            grafico_base64,
        ),
    )


def mostrar_calculo_integracion_numerica_simpson3_8(request):
    funcion = request.POST['entrada-funcion']
    extremo_izquierdo = float(request.POST['entrada-extremo-izquierdo'])
    extremo_derecho = float(request.POST['entrada-extremo-derecho'])
    cantidad_divisiones = int(request.POST['entrada-cantidad-divisiones'])
    resultado = objCalculadora.calcular_integral_numerica(
        "simpson 3/8", funcion, extremo_izquierdo, extremo_derecho, cantidad_divisiones)
    grafico_base64 = Calculadora.generar_grafico(funcion, extremo_izquierdo, extremo_derecho)
    return render(
        request,
        'integrales/simpson3_8.html',
        context=_contexto_integral(
            "Integracion por Simpson 3/8",
            "Integracion por Simpson 3/8",
            funcion,
            extremo_izquierdo,
            extremo_derecho,
            cantidad_divisiones,
            resultado,
            grafico_base64,
        ),
    )


def mostrar_calculo_integracion_numerica_montecarlo(request):
    funcion = request.POST['entrada-funcion']
    extremo_izquierdo = float(request.POST['entrada-extremo-izquierdo'])
    extremo_derecho = float(request.POST['entrada-extremo-derecho'])
    cantidad_puntos = int(request.POST['entrada-cantidad-puntos'])
    resultado = objCalculadora.calcular_integral_numerica(
        "montecarlo", funcion, extremo_izquierdo, extremo_derecho, cantidad_puntos)
    grafico_base64 = Calculadora.generar_grafico(funcion, extremo_izquierdo, extremo_derecho)
    return render(
        request,
        'integrales/montecarlo.html',
        context=_contexto_integral(
            "Integracion por Montecarlo",
            "Integracion por Montecarlo",
            funcion,
            extremo_izquierdo,
            extremo_derecho,
            cantidad_puntos,
            resultado,
            grafico_base64,
            cantidad_key='cantidadPuntos',
        ),
    )
