from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import SignUpSerializer, LoginSerializer, ProfileSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from .permissions import IsAdminOrOwner
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken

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
        
        
class LogoutAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get('refresh')

        if not refresh_token:
            raise ValidationError({
                'msg': 'Refresh token is required.',
                'status': status.HTTP_400_BAD_REQUEST
            })

        token = RefreshToken(refresh_token)
        token.blacklist()

        return Response({
            'msg': 'Logged Out!',
            'status': status.HTTP_200_OK
        })
        

        

        

        