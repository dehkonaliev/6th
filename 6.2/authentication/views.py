from django.shortcuts import render
from .models import CustomUser
from .serializer import UserSignUpSerializer, ProfileSerializer, UserLoginSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAdminUser, IsAuthenticatedOrReadOnly, IsAuthenticated, AllowAny

class SignUpAPI(APIView):
    def post(self, request):
        serializer = UserSignUpSerializer(data=request.data)
        
        if serializer.is_valid():
            user_data = serializer.validated_data
            user_data.pop('password2')
            user = CustomUser.objects.create_user(**user_data)
            
            return Response({
                'message': "Signed up succesfully!",
                'status': status.HTTP_201_CREATED,
                'data': UserSignUpSerializer(user).data
            })
            
class LoginView(APIView):
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'msg': "Logged In",
            'status': status.HTTP_200_OK,
            'token': token.key,
        })
        
        
            
            
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        serializer = ProfileSerializer(request.user)
        
        return Response({
            'msg': "Profile Page",
            'status': status.HTTP_200_OK,
            'data': ProfileSerializer(request.user)
        })
        
    