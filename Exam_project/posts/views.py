from django.shortcuts import render, get_object_or_404
from .models import Post, Comment, Like
from .serializers import PostSerializer, PostUpdateSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .permissions import IsOwnerOrAdmin, IsAuthenticatedAndNotOwner
from rest_framework.permissions import IsAuthenticated


class CreateListAPI(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = PostSerializer(data=request.data, context={'author':request.user})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': 'Post Created!',
            'status': status.HTTP_201_CREATED,
            'data': serializer.data
        })
        
    def get(self, request):
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True, context={'request': request})
        
        return Response({
                    'msg': 'Post List!',
                    'status': status.HTTP_200_OK,
                    'data': serializer.data
                })
        
        
class UpdateDeleteDetailAPI(APIView):
    permission_classes = [IsOwnerOrAdmin]
    def get_object(self, pk):
        post = get_object_or_404(Post, pk=pk)
        self.check_object_permissions(self.request, post)
        return post

    def patch(self, request, pk):
        post = self.get_object(pk)
        serializer = PostUpdateSerializer(instance=post, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': "Post Updated!",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    def delete(self, request, pk):
        post = self.get_object(pk)
        post.delete()
        
        return Response({
            'msg': 'Post deleted!',
            'status': status.HTTP_204_NO_CONTENT
        })
        
    def get(self, request, pk):
        post = self.get_object(pk)
        serializer = PostUpdateSerializer(post, context={'request': request})
        return Response({
            'msg': 'Post Detail',
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })


class LikeAPI(APIView):
    permission_classes = [IsAuthenticatedAndNotOwner]
    
    def get_object(self, pk):
            post = get_object_or_404(Post, pk=pk)
            self.check_object_permissions(self.request, post)
            return post
        
    def post(self, request, pk):
        post = self.get_object(pk)
        like, created = Like.objects.get_or_create(user=request.user, post=post)
        
        if not created:
            like.delete()
            return Response({
                'msg': "Unliked",
                'status': status.HTTP_200_OK,
                'post ID': post.pk 
            })
            
        return Response({
            'msg': "Liked",
            'status': status.HTTP_200_OK,
            'post ID': post.pk 
        })
        