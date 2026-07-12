from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer): #  Inherit from ModelSerializer
    class Meta:
        model = Post
        fields = '__all__'
        
class SearchSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=30, required=False)
    desc = serializers.CharField(max_length=100, required=False)
    body = serializers.CharField(max_length=100, required=False)
    
    class Meta:
        model = Post
        fields = ['title', 'desc', 'body']