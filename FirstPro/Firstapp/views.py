from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def Index(request):
    print('Hi')
    st='<h1> Welcome to our first Django Application </h1>'
    st='<h1> Welcome to our first Django Application </h1>'
    return HttpResponse(st) 
