from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('teacher',views.tech, name="tech")
  
]