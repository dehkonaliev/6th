from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name

class Post(models.Model):
    author = models.ForeignKey('users.CustomUser', on_delete=models.CASCADE, related_name='posts')
    title = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='posts/', blank=True, null=True)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, blank=True, null=True, on_delete=models.SET_NULL)
    
    def __str__(self):
        return self.title
    
class Like(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey('users.CustomUser', on_delete=models.CASCADE)
    liked_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'post']

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey('users.CustomUser', on_delete=models.CASCADE)
    context = models.CharField(max_length=2000)
    commented_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.user.username
    