from django.contrib import admin
from .views import Post, Comment, Like

admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Like)