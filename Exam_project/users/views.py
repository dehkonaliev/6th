from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import SignUpSerializer, LoginSerializer, ProfileSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from .permissions import IsAdminOrOwner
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
    

class ProfileAPI(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        serializer = ProfileSerializer(request.user)
        return Response({
            'msg': "Profile Page!",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
    def patch(self, request):
        serializer = ProfileSerializer(instance=request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'msg': "Profile Updated!",
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })
        
        
        