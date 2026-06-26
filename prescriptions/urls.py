from django.urls import path
from . import views

app_name = 'prescriptions'

urlpatterns = [
    path('', views.prescription_list, name='prescription_list'),
    path('create/', views.prescription_add, name='prescription_add'),
    path('<int:pk>/update/',views.prescription_edit,name='prescription_edit'),
    path('<int:pk>/delete/',views.prescription_delete,name='prescription_delete'),
]