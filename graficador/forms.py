from django import forms


class GraficadorForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)

    HTML_MAP = {'entrada-funcion': 'funcion'}
