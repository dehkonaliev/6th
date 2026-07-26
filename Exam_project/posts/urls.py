from django.urls import path
from .views import (CreateListAPI, UpdateDeleteDetailAPI, LikeAPI, CommentPostListAPI, CommentDeleteUpdateAPI,
                    SearchPostsAPI, FilterPostsAPI)

urlpatterns = [
    path('create_list', CreateListAPI.as_view()),
    path('update_delete_detail/<int:pk>', UpdateDeleteDetailAPI.as_view()),
    path('like_dislike/<int:pk>', LikeAPI.as_view()),
    path('comment_post_list/<int:pk>', CommentPostListAPI.as_view()),
    path('comment_delete_update/<int:pk>', CommentDeleteUpdateAPI.as_view()),
    path('search', SearchPostsAPI.as_view()),
    path('filter', FilterPostsAPI.as_view()),
    
]