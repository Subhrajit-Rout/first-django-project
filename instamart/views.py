from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def insta(request):
    return render(request,'insta.html')

def message(request):
    return HttpResponse("Thank you")