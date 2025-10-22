from django.shortcuts import render

from django.http import HttpResponse

def hello(request):
    return HttpResponse("Witaj w Django!")

def hello_name(request, name):
    return HttpResponse(f"Witaj, {name}!")
from django.shortcuts import render

def hello_template(request, name):
    return render(request, "witaj/hello.html", {"name": name})
from datetime import datetime

def show_time(request):
    current_time = datetime.now()
    formatted_time = current_time.strftime("Dzisiaj jest: %d.%m.%Y, godzina: %H:%M")
    return render(request, "witaj/time.html", {"time": formatted_time})
