from django.shortcuts import render
from django.http import HttpResponse
# ==========================Index Function============================
def index(request):
    return render(request,'index.html')


# ==========================About Function============================
def about(request):
    return render(request,'about.html')

# ==========================Log In Function============================
def logIn(request):
    return render(request,'logIn.html')

# ==========================Sing Up Function============================
def singUp(request):
    return render(request,'singUp.html')


# ==========================Cow face Function============================
def cowFace(request):
    return render(request,'cowFace.html')

# ==========================Add Cow Function============================
def addCow(request):
    return render(request,'addCow.html')
