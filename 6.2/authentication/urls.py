from django.urls import path
from .views import SignUpAPI

urlpatterns = [
    path('authenticate', SignUpAPI.as_view())
]