from django import forms


class IntegralForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)
    extremo_izquierdo = forms.FloatField()
    extremo_derecho = forms.FloatField()
    cantidad_divisiones = forms.IntegerField(min_value=1, max_value=100000)

    HTML_MAP = {
        'entrada-funcion': 'funcion',
        'entrada-extremo-izquierdo': 'extremo_izquierdo',
        'entrada-extremo-derecho': 'extremo_derecho',
        'entrada-cantidad-divisiones': 'cantidad_divisiones',
    }

    def clean(self):
        cleaned = super().clean()
        a = cleaned.get('extremo_izquierdo')
        b = cleaned.get('extremo_derecho')
        if a is not None and b is not None and a >= b:
            raise forms.ValidationError('El extremo izquierdo debe ser menor que el derecho.')
        return cleaned


class MonteCarloForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)
    extremo_izquierdo = forms.FloatField()
    extremo_derecho = forms.FloatField()
    cantidad_puntos = forms.IntegerField(min_value=1, max_value=500000)

    HTML_MAP = {
        'entrada-funcion': 'funcion',
        'entrada-extremo-izquierdo': 'extremo_izquierdo',
        'entrada-extremo-derecho': 'extremo_derecho',
        'entrada-cantidad-puntos': 'cantidad_puntos',
    }

    def clean(self):
        cleaned = super().clean()
        a = cleaned.get('extremo_izquierdo')
        b = cleaned.get('extremo_derecho')
        if a is not None and b is not None and a >= b:
            raise forms.ValidationError('El extremo izquierdo debe ser menor que el derecho.')
        return cleaned
