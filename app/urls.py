from django.urls import path
from app.views import *
urlpatterns=[
    path('show/',show),
    path('show2/',show2),
    path('show3/',show3),
]
