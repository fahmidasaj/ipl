from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h2>CAPTAIN : hardik pandya</h2>')
def viceCaptain(request):
    return HttpResponse('<h2>VICECAPTAIN : Kumar Yadav</h2>')