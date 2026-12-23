from django.shortcuts import render
from .models import YouTubeUser
from django.core.cache import cache

# Create your views here.
def user_list(request):
    users = cache.get('user_data')

    if not users:
        print("cache miss:Fetching data from database")
        users=YouTubeUser.objects.all()
        cache.set('users_data',users,timeout=60)
    else:
        print("Cache hit:Fetching data from cache")

    return render(request,'user_list.html',{'users':users})
    
    

