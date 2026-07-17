from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_fee, name='add_fee'),
    path('view/', views.view_fees, name='view_fees'),
]