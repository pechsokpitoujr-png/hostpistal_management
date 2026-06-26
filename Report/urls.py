from django.urls import path
from . import views

urlpatterns = [
    path('', views.userlogin, name="login"),
    path('home/', views.report, name="home"),
    path('logout/', views.userLogout, name="logout"),
]
