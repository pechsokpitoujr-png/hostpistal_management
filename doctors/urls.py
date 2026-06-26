from django.urls import path
from . import views

app_name = 'doctors'

urlpatterns = [
    path('', views.doctor_list, name='doctor_list'),
    path('add/', views.doctor_add, name='doctor_add'),
    path('edit/<int:pk>/', views.doctor_edit, name='doctor_edit'),
    path('delete/<int:pk>/', views.doctor_delete, name='doctor_delete'),
]