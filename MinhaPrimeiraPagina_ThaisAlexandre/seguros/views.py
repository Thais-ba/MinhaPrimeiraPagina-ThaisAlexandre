from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Seguro
from .forms import ClienteForm, SeguroForm, SinistroForm

def home(request):
    return render(request, 'seguros/home.html')

# para inserir dados
def inserir_cliente(request):
    form = ClienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'seguros/formulario.html', {'form': form, 'titulo': 'Cadastrar Cliente'})

# busca
def buscar_seguro(request):
    query = request.GET.get('q')
    resultados = []
    if query:
        resultados = Seguro.objects.filter(tipo__icontains=query)
    return render(request, 'seguros/buscar.html', {'resultados': resultados, 'query': query})