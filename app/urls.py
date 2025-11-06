from django.urls import path
from app.views import *

app_name='app'

urlpatterns=[
    path('inheritance/',inheritance,name='inheritance'),
    path('CheckNumbers/',CheckNumbers,name='CheckNumbers'),
    path('evenorodd/',evenorodd,name='evenorodd'),
    path('factors/',factors,name='factors'),
    path('reverse/',reverse,name='reverse'),
    path('palindrome/',palindrome,name='palindrome'),
    path('armstrong/',armstrong,name='armstrong'),
    path('disarium/',disarium,name='disarium'),
    path('prime/',prime,name='prime'),
    path('strong/',strong,name='strong'),
    path('perfect/',perfect,name='perfect'),
    path('neon/',neon,name='neon'),
    path('spy/',spy,name='spy'),
    path('happy/',happy,name='happy'),
    path('composite/',composite,name='composite'),
    path('binarytodecimal/',binarytodecimal,name='binarytodecimal'),
    path('decimaltobinary/',decimaltobinary,name='decimaltobinary'),
    path('evilorodious/',evilorodious,name='evilorodious'),
    path('palyprime/',palyprime,name='palyprime'),
    path('emirp/',emirp,name='emirp'),
]