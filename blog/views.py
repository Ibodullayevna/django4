from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request,'blog/home.html')

def contact(request):
    return render(request,'blog/contact.html')

def about(request):
    return render(request,'blog/about.html')


def main(request):
    return render(request,'blog/main.html')