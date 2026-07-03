from django.urls import path, include
from .views import PostListCreateAPIView, PostDetailUpdateDestroyView

urlpatterns = [
    path('posts', PostListCreateAPIView.as_view(), name='posts'),
    path('posts/<int:pk>', PostDetailUpdateDestroyView.as_view(), name='post')
]