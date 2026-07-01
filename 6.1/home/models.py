from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=20)
    desc = models.CharField(max_length=200, blank=True, null=True)
    body = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.title