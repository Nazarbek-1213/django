from django.urls import path

from app1.views import *
urlpatterns=[
    path('info/',info),
    path('info1/',info1),
    path('info2/',info2),
]