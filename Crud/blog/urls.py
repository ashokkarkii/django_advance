from django.urls import path
from . import views

urlpatterns=[
    path('',views.create_data,name="create_data"),
    path('show/',views.show_data,name='show_data'),

]