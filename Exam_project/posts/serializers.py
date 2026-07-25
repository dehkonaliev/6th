from rest_framework import serializers, status
from rest_framework.exceptions import ValidationError
from .models import Post, Comment, Like

class PostSerializer(serializers.ModelSerializer):
    author = serializers.CharField(required=False)
    class Meta:
        model = Post
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
        
    def create(self, validated_data):
        validated_data['author'] = self.context['author']
        post = Post(**validated_data)
        post.save()
        
        return post
    
class PostUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'body', 'photo']
        read_only_fields = ['id']
        
        