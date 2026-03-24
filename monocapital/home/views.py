from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def whyus(request):
    return render(request,'whyus.html')