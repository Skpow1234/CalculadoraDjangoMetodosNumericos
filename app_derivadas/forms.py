from django import forms


class DerivadaNumericaForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)
    orden_derivada = forms.IntegerField(min_value=1, max_value=10)
    numero = forms.FloatField()

    HTML_MAP = {
        'entrada-funcion': 'funcion',
        'entrada-orden-derivada': 'orden_derivada',
        'entrada-numero': 'numero',
    }


class DerivadaSimbolicaForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)
    orden_derivada = forms.IntegerField(min_value=1, max_value=10)

    HTML_MAP = {
        'entrada-funcion': 'funcion',
        'entrada-orden-derivada': 'orden_derivada',
    }
