from django.urls import path
from .views import SignUpAPI, LoginAPI, ProfileAPI

urlpatterns = [
    path('signup', SignUpAPI.as_view()),
    path('login', LoginAPI.as_view()),
    path('profile', ProfileAPI.as_view())
]