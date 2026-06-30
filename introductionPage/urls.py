from django.urls import path, include
from . import views
import django_eventstream 

# app_name = "introductionPage"

urlpatterns = [
    path("", views.welcome, name="intro-welcome"),
    # path("events/", include(django_eventstream.urls), {"channels": ["test"]}, name="events"),
    # path("generate-response/<str:user_query>/", views.generateResponse, name="generate-response")
]
