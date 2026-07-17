from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


def home(request):
    return render(request, "home.html")


urlpatterns = [
    path('', home, name='home'),

    path('admin/', admin.site.urls),

    path('api/', include('users.urls')),
    path('api/', include('tasks.urls')),
]