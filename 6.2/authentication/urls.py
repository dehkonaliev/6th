from django.urls import path
from .views import SignUpAPI, ProfileView, LoginView

urlpatterns = [
    path('authenticate', SignUpAPI.as_view()),
    path('profile', ProfileView.as_view()),
    path('login', LoginView.as_view())
]