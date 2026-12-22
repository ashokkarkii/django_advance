from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def set_cookie(request):
    response=HttpResponse("cookie set successfully")
    response.set_cookie('username','Mohit Kumar',max_age=60*60*24)
    response.set_cookie('course','Django Full course',max_age=60*60*24)
    return response

def get_cookie(request):
    username=request.COOKIES.get('username','GUEST')
    course=request.COOKIES.get('course','No Course selected')
    if 'username' in request.COOKIES:
        return HttpResponse(f"Username:{username},Course:{course}")
    else:
        return HttpResponse("No cookies found")

def delete_cookie(request):
    response=HttpResponse("cookie Deleted Successfully")
    response.delete_cookie('username')
    response.delete_cookie('course')
    return response

    