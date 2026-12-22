from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student

# Create your views here.
def set_session(request):
    if request.method=='POST':
        username=request.POST.get("username")
        course=request.POST.get("course")


        request.session['username']=username
        request.session['course']=course


        return render(request,"base.html")
    return render(request,'form.html')

    

def get_session(request):
    return render(request,"show_session.html")

def sure_delete(request):
    return render(request,"sure.html")




def delete_session(request):
    request.session.flush()
    return HttpResponse("All session data deleted successfully")



