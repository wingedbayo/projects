from django.urls import path
from . import views

urlpatterns = [
    path("", views.va_home, name="va-home"),
]
