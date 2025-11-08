from django.shortcuts import render
from django.http import JsonResponse
import json
import os
from django.http import HttpResponse
from django.conf import settings

def info(request):
    file_path = os.path.join(settings.BASE_DIR, 'data.json')
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return JsonResponse(data)

def info1(request):

    return HttpResponse("info1")

def info2(request):
    a = {
        "name": "Ali",
        "age": "20"
    }
    return JsonResponse(a)

