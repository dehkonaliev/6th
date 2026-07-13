from django.urls import path, include
from .views import list_create, detail_update_delete
from rest_framework.routers import DefaultRouter

urlpatterns = [
    path('posts', list_create),
    path('detail/<int:pk>', detail_update_delete)
]

# router = DefaultRouter()
# router.register(r'posts', PostCrud, basename='posts')

# urlpatterns = [
#     path('', include(router.urls)),
# ]
