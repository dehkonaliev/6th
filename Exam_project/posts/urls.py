from django.urls import path
from .views import CreateListAPI, UpdateDeleteDetailAPI

urlpatterns = [
    path('create_list', CreateListAPI.as_view()),
    path('update_delete_detail/<int:pk>', UpdateDeleteDetailAPI.as_view()),
]