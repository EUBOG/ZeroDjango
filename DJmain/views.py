from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Это Zero-проект на ZeroDjango</h1>")

def new(request):
    return HttpResponse("<h1>Это страница номер два Zero проекта на ZeroDjango</h1>")

def data(request):
    return HttpResponse("<h1>Это страница с какими-то данными Zero проекта на ZeroDjango</h1>")

def test(request):
    return HttpResponse("<h1>Это страница с какими-то тестами Zero проекта на ZeroDjango</h1>")