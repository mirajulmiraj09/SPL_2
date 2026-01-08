from django.shortcuts import render

# Create your views here.

def home_page(request):
    return render(request,'home.html')


def profileView(request):
    return render(request,'profile.html')