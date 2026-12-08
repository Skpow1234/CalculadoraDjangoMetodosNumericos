from django import forms


class NumeroConversionForm(forms.Form):
    numero = forms.CharField(max_length=128, min_length=1)

    HTML_MAP = {'entrada-numero': 'numero'}


class IEEE32BitsForm(forms.Form):
    signo = forms.RegexField(regex=r'^[01]$', max_length=1)
    exponente = forms.RegexField(regex=r'^[01]{1,8}$', max_length=8)
    mantisa = forms.RegexField(regex=r'^[01]{1,23}$', max_length=23)

    HTML_MAP = {
        'Signo32Bits': 'signo',
        'Exponente32Bits': 'exponente',
        'Mantisa32Bits': 'mantisa',
    }


class IEEE64BitsForm(forms.Form):
    signo = forms.RegexField(regex=r'^[01]$', max_length=1)
    exponente = forms.RegexField(regex=r'^[01]{1,11}$', max_length=11)
    mantisa = forms.RegexField(regex=r'^[01]{1,52}$', max_length=52)

    HTML_MAP = {
        'Signo64Bits': 'signo',
        'Exponente64Bits': 'exponente',
        'Mantisa64Bits': 'mantisa',
    }
