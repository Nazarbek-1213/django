from django.shortcuts import render
from django.http import JsonResponse
from django.http import HttpResponse
import json

def info(request):
    with open("data.json","r") as file:
        data=json.load(file)
    return JsonResponse(data)
def info1(request):
    return HttpResponse("info1")
def info2(request):
    return JsonResponse(info2)

