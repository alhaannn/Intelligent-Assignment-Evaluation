"""
URL configuration for evaluator app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_assignment, name="create_assignment"),
    path("submit/<int:assignment_id>/", views.submit_assignment, name="submit_assignment"),
    path("results/<int:submission_id>/", views.results, name="results"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
