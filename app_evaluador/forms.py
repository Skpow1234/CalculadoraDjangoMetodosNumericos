from django import forms


class EvaluadorForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)
    numero = forms.FloatField()

    HTML_MAP = {
        'entrada-funcion': 'funcion',
        'entrada-numero': 'numero',
    }
