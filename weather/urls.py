from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path('daily-report/', views.daily_report, name='daily_report'),
    path('weekly-report/', views.weekly_report, name='weekly_report'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path("delete_entry/",views.delete_entry,name="delete_entry"),
]