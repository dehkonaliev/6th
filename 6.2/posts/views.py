from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from rest_framework.viewsets import ViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Post
from rest_framework import status
from .serializers import PostSerializer, SearchSerializer

class PostList(APIView):
    def get(self, request):
        page = int(request.GET.get('page', 1))
        page_size = 2
        start, end = page * page_size - page_size, page * page_size
        posts = Post.objects.all()[start:end]
        serializer = PostSerializer(posts, many=True)
        
        return Response({
            'msg': "Post List!",
            'status': status.HTTP_200_OK,
            'data': serializer.data,
        })
        
class SearchPost(APIView):
    def get(self, request):
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        
        return Response({
            'msg': "Post List!",
            'status': status.HTTP_200_OK,
            'data': serializer.data,
        })
        
    def post(self, request):
        serializer = SearchSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        title = serializer.validated_data.get('title')
        desc = serializer.validated_data.get('desc')
        body = serializer.validated_data.get('body')

        posts = Post.objects.all()

        if title:
            posts = posts.filter(title__icontains=title)
        if desc:
            posts = posts.filter(desc__icontains=desc)
        if body:
            posts = posts.filter(body__icontains=body)

        return Response({
            'msg': 'Searched data',
            'status': status.HTTP_200_OK,
            'data': PostSerializer(posts, many=True).data,
        })
        
            
        