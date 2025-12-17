from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Wish(request):
    message="<h1> Hello Django</h1>"
    return HttpResponse(message)