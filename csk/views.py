from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>CAPTAIN: MSD</h1>')
def viceCaptain(request):
    return HttpResponse('<h2>vice captain:Ruturaj Gaikwad</h2>')
