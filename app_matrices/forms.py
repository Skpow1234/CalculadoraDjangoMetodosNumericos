from django import forms
import re


class GuardarMatrizForm(forms.Form):
    nombre = forms.RegexField(regex=r'^[A-Za-z]+$', max_length=8)
    datos = forms.CharField(min_length=1, max_length=5000)

    HTML_MAP = {
        'nombreMatriz': 'nombre',
        'datosMatriz': 'datos',
    }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre'].upper()
        if nombre == 'X':
            raise forms.ValidationError('El nombre X esta reservado.')
        return nombre

    def clean_datos(self):
        datos = self.cleaned_data['datos'].strip()
        if not datos:
            raise forms.ValidationError('Los datos de la matriz son obligatorios.')
        return datos


class CalculoMatrizForm(forms.Form):
    expresion = forms.CharField(min_length=1, max_length=500)

    HTML_MAP = {'entradaExpresionCalculo': 'expresion'}
