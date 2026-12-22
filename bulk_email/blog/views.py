from django.shortcuts import render
from django.core.mail import send_mass_mail
from django.contrib.auth.models import User
from django.http import HttpResponse

# Create your views here.

def send_bulk_email(request):
    messages1 = ('welcome Use 1','Hello user 1,welcome to our platform','ashokkarke12@gmail.com',['ashokkarkeee@gmail.com'])
    messages2 = ('welcome Use 2','Hello user 1,welcome to our platform','ashok.201609@ncit.edu.np',['ashokkarkeee@gmail.com'])

    send_mass_mail((messages1,messages2),fail_silently=False)
    return HttpResponse("Bluk emails sent successfully")
    

    
