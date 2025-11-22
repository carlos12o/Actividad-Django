from django.shortcuts import render

def pruebas(request):
    return render(request, 'core/pruebas.html' )

def pagina(request):
    return render(request, 'core/Djando.html')
