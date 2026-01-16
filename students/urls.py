from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('add/', views.add_student),
    path('delete/<int:id>/', views.delete_student),
]
