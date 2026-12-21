from django.shortcuts import render,redirect
from .models import Student

# Create your views here.
def create_data(request):
    if request.method =="POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')

        Student.objects.create(name=name,age=age,email=email)
        return redirect('create_data')
    return render(request,'blog/add.html')

def show_data(request):
    students=Student.objects.all()
    return render(request,"blog/show.html",{'students':students})