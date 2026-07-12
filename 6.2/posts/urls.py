from django.urls import path, include
from .views import PostList, SearchPost

urlpatterns = [
    path('posts', PostList.as_view()),
    path('search', SearchPost.as_view())
]