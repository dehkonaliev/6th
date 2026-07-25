from django.shortcuts import render, get_object_or_404
from .models import Post, Comment, Like
from .serializers import PostSerializer, PostUpdateSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .permissions import IsOwnerOrAdmin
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