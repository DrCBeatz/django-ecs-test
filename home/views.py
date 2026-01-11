# home/views.py

from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse('<h1>Oh hai!</h1')

def healthz(request):
    return HttpResponse('ok')