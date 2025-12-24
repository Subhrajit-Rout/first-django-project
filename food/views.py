from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def foo(request):
    return render(request,'foo.html')

def message(request):
    return HttpResponse("Thank you")