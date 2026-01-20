from django import forms
from .models import Cliente, Seguro, Sinistro

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'

class SeguroForm(forms.ModelForm):
    class Meta:
        model = Seguro
        fields = '__all__'

class SinistroForm(forms.ModelForm):
    class Meta:
        model = Sinistro
        fields = '__all__'