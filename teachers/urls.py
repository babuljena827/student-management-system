from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('add/', views.add_teacher, name='add_teacher'),
    path('search/', views.search_teachers, name='search_teachers'),
]