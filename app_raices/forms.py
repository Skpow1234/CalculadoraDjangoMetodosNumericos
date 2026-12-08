from django import forms


class IntervaloRaizForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)
    limite_inferior = forms.FloatField()
    limite_superior = forms.FloatField()
    error_tolerado = forms.FloatField(min_value=1e-15, max_value=1.0)

    HTML_MAP = {
        'entrada-funcion': 'funcion',
        'entrada-limite-inferior': 'limite_inferior',
        'entrada-limite-superior': 'limite_superior',
        'entrada-error-tolerado': 'error_tolerado',
    }

    def clean(self):
        cleaned = super().clean()
        inferior = cleaned.get('limite_inferior')
        superior = cleaned.get('limite_superior')
        if inferior is not None and superior is not None and inferior >= superior:
            raise forms.ValidationError('El limite inferior debe ser menor que el superior.')
        return cleaned


class NewtonRaphsonForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)
    punto_inicial = forms.FloatField()
    error_tolerado = forms.FloatField(min_value=1e-15, max_value=1.0)

    HTML_MAP = {
        'entrada-funcion': 'funcion',
        'entrada-punto-inicial': 'punto_inicial',
        'entrada-error-tolerado': 'error_tolerado',
    }


class PolinomioForm(forms.Form):
    funcion = forms.CharField(max_length=200, min_length=1)

    HTML_MAP = {'entrada-funcion': 'funcion'}
