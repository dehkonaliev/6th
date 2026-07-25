from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import SignUpSerializer, LoginSerializer
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

class SignUpAPI(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = SignUpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        return Response(
            SignUpSerializer(user).data,
            status=status.HTTP_201_CREATED
        )
        
class LoginAPI(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
        
        
        