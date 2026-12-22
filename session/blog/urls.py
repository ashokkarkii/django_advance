from django.urls import path
from . import views

urlpatterns=[
    path('',views.set_session,name="set_session"),
    path('get-session/',views.get_session,name="get_session"),
    path('sure-delete/',views.sure_delete,name="sure_delete"),
    path('delete-session/',views.delete_session,name="delete_session"),

]