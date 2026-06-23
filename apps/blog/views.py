from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


# Function Based View (FBV)
#
def my_first_view(request: HttpRequest) -> HttpResponse:
    return render(request, "first_view.html")


def counter(request: HttpRequest, num:str) -> HttpResponse:
    return HttpResponse (f'<h1>Counter {num}</h1>') 