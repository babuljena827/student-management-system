from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_grade, name='add_grade'),
    path('view/', views.view_grades, name='view_grades'),
    path('report-card/', views.download_report_card, name='download_report_card'),
]