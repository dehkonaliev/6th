from django.shortcuts import render, get_object_or_404
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Post
from rest_framework import status
from .serializers import PostSerializer


class PostCRUD(ViewSet):
    def list(self, request):
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        
        return Response({
            'msg': "Post List!",
            'status': status.HTTP_200_OK,
            'data': serializer.data,
        })
        
    def create(self, request, pk):
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': 'Post created!',
            'status': status.HTTP_201_CREATED,
            'data': serializer.data
        })
        
    def retrieve(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        # if not post:
        #     raise ValidationError({
        #         'msg': "Post not found!",
        #         'status': status.HTTP_204_NO_CONTENT,
        #     })
            
        serializer = PostSerializer(post)
            
        return Response({
            'msg': "Post detail",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    def destroy(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        if not post:
            raise ValidationError({
                'msg': "Post not found!",
                'status': status.HTTP_204_NO_CONTENT,
            })
            
        post.delete()
            
        return Response({
            'msg': "Post deleted",
            'status': status.HTTP_200_OK,
        })
        
    def partial_update(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        if not post:
            raise ValidationError({
                'msg': "Post not found!",
                'status': status.HTTP_204_NO_CONTENT,
            })
            
        serializer = PostSerializer(data=request.data, instance=post, partial=True)
            
        return Response({
            'msg': "Post partially updated",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    def update(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        if not post:
            raise ValidationError({
                'msg': "Post not found!",
                'status': status.HTTP_204_NO_CONTENT,
            })
            
        serializer = PostSerializer(data=request.data, instance=post, partial=True)
            
        return Response({
            'msg': "Post updated",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
    
