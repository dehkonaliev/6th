from rest_framework import serializers, status
from rest_framework.exceptions import ValidationError
from .models import Post, Comment, Like

class PostSerializer(serializers.ModelSerializer):
    author = serializers.CharField(required=False)
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    is_liked = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = ['id', 'title', 'body', 'author', 'category', 'likes_count', 'comments_count', 'is_liked']
        read_only_fields = ['id', 'created_at', 'likes_count', 'author', 'comments_count', 'is_liked']
        
    def get_likes_count(self, obj):
        return obj.likes.count()
    
    def get_comments_count(self, obj):
        return obj.likes.count()
        
    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request.user and request.user.is_authenticated:
            return obj.likes.filter(user=request.user).exists()
        return False
    
    
    
        
    def create(self, validated_data):
        validated_data['author'] = self.context['author']
        validated_data.pop('likes_count')
        validated_data.pop('comments_count')
        validated_data.pop('is_liked')
        post = Post(**validated_data)
        post.save()
        
        return post
    
class PostUpdateSerializer(serializers.ModelSerializer):
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    is_liked = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = ['id', 'title', 'body', 'photo', 'category', 'likes_count', 'comments_count', 'is_liked']
        read_only_fields = ['id', 'likes_count', 'comments_count', 'is_liked']
        
    def get_likes_count(self, obj):
            return obj.likes.count()
        
    def get_comments_count(self, obj):
        return obj.likes.count()
        
    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request.user and request.user.is_authenticated:
            return obj.likes.filter(user=request.user).exists()
        return False
        
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.body = validated_data.get('body', instance.body)
        instance.category = validated_data.get('category', instance.category)
        instance.save()
        
        return instance