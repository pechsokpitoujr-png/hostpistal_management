from django.urls import path
from . import views

app_name = 'drugs'

urlpatterns = [
    path('', views.drug_list, name='drug_list'),
    path('add/', views.drug_add, name='drug_add'),
    path('edit/<int:pk>/', views.drug_edit, name='drug_edit'),
    path('delete/<int:pk>/', views.drug_delete, name='drug_delete'),
]