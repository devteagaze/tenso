from django.shortcuts import render
from django.http import HttpResponse

def lista_clientes(request):
    return render(request, 'clientes/lista_clientes.html')
def lsita_clientes(request):
    return HttpResponse("Lista de clientes")