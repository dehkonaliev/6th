from django.urls import path, include
from .views import PostCRUD
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'posts', PostCRUD, basename='posts')

urlpatterns = [
    path('', include(router.urls)),
]
