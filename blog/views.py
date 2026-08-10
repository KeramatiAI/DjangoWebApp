from django.shortcuts import render
from django.template.context_processors import request


# Create your views here.
def index(reguest):
    return render(request,'blog/index.html')

def posts(request):
    return render(request,'blog/all-posts.html')

def single_post(request,slug):
    render(request,'blog/post-detail.html')

