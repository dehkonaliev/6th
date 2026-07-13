from django.shortcuts import render, get_object_or_404
from rest_framework.viewsets import ViewSet
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from home.models import Post
from rest_framework import status
from home.serializers import PostSerializer



@api_view(['GET', 'POST'])
def list_create(request):
    if request.method == "GET":
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        
        return Response({
            'msg': "Post list",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    elif request.method == 'POST':
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': "Created!",
            'status': status.HTTP_201_CREATED,
            'data': serializer.data
        })
        
        
@api_view(['GET', 'PATCH', 'PUT', 'DELETE'])
def detail_update_delete(request, pk):
    if request.method == "GET":
        post = get_object_or_404(Post, pk=pk)
        serializer = PostSerializer(post)
        
        return Response({
            'msg': "Detail",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    elif request.method == 'PATCH':
        post = get_object_or_404(Post, pk=pk)
        serializer = PostSerializer(instance=post, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': "Partially update!",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    elif request.method == 'PUT':
        post = get_object_or_404(Post, pk=pk)
        serializer = PostSerializer(instance=post, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': "Update!",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    elif request.method == 'DELETE':
        post = get_object_or_404(Post, pk=pk)
        post.delete()
        
        return Response({
            'msg': "Deleted!",
            'status': status.HTTP_200_OK,
        })
        
    


# class PostCrud(ViewSet):
#     def list(self, request):
#         posts = Post.objects.all()
#         serializer = PostSerializer(posts, many=True)
        
#         return Response({
#             'msg': 'Post List!',
#             'status': status.HTTP_200_OK,
#             'data': serializer.data
#         })
        
#     def create(self, request):
#         serializer = PostSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
        
#         return Response({
#             'msg': 'Created!',
#             'status': status.HTTP_201_CREATED,
#             'data': serializer.data
#         })
        
#     def retrieve(self, request, pk):
#         post = Post.objects.filter(pk=pk).first()
#         if not post:
#             raise ValidationError({
#                 'msg': "Post not found!",
#                 'status': status.HTTP_204_NO_CONTENT
#             })
            
#         serializer = PostSerializer(post)
        
#         return Response({
#             'msg': 'Post Detail!',
#             'status': status.HTTP_200_OK,
#             'data': serializer.data
#         })
        
#     def destroy(self, request, pk):
#         post = Post.objects.filter(pk=pk).first()
#         if not post:
#             raise ValidationError({
#                 'msg': "Post not found!",
#                 'status': status.HTTP_204_NO_CONTENT
#             })
            
#         post.delete()
        
#         return Response({
#             'msg': 'Post Deleted!',
#             'status': status.HTTP_200_OK,
#         })
        
#     def partial_update(self, request, pk):
#         post = Post.objects.filter(pk=pk).first()
#         if not post:
#             raise ValidationError({
#                 'msg': "Post not found!",
#                 'status': status.HTTP_204_NO_CONTENT
#             })
            
#         serializer = PostSerializer(data=request.data, instance=post, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
            
#         return Response({
#             'msg': 'Post partially updated!',
#             'status': status.HTTP_200_OK,
#             'data': serializer.data
#         })
    
    
#     def update(self, request, pk):
#         post = Post.objects.filter(pk=pk).first()
#         if not post:
#             raise ValidationError({
#                 'msg': "Post not found!",
#                 'status': status.HTTP_204_NO_CONTENT
#             })
            
#         serializer = PostSerializer(data=request.data, instance=post)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
            
#         return Response({
#             'msg': 'Post updated!',
#             'status': status.HTTP_200_OK,
#             'data': serializer.data
#         })
        