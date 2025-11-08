from django.shortcuts import render
from django.http import HttpResponse

def show(request):
    return HttpResponse("show")
def show2(request):
    return HttpResponse("show2")
def show3(request):
    return HttpResponse("show3")


