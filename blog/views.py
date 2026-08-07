from django.shortcuts import render
from django.template.context_processors import request


# Create your views here.
def index(reguest):
    return render(request,'blog/index.html')

def posts(request):
    pass

def single_post(request):
    pass

