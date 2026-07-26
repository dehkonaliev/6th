from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from .serializers import SignUpSerializer, LoginSerializer, ProfileSerializer, FollowSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from .permissions import IsAdminOrOwner
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken
from .models import CustomUser
from rest_framework.parsers import MultiPartParser, FormParser

class SignUpAPI(APIView):
    parser_classes = [MultiPartParser, FormParser]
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
    parser_classes = [MultiPartParser, FormParser]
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
        
class FollowToggleAPI(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, pk):
        follow_user = get_object_or_404(CustomUser, pk=pk)
        if follow_user == request.user:
            raise ValidationError({
                'msg': "You can't follow yourself!",
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        if request.user.following.filter(pk=follow_user.pk).exists():
            request.user.following.remove(follow_user)
            return Response({
                'msg': f'Unfollowed! {follow_user.username}',
                'status': status.HTTP_200_OK
            })
            
        request.user.following.add(follow_user)
        return Response({
            'msg': f'Followed! {follow_user.username}',
            'status': status.HTTP_200_OK
        })
        
class FollowersAPI(APIView):
    permission_classes = [AllowAny]
    def get(self, request, pk):
        user = get_object_or_404(CustomUser, pk=pk)
        followers = user.followers.all()
        following = user.following.all()
        following_serializer = FollowSerializer(following, many=True)
        followers_serializer = FollowSerializer(followers, many=True)
        
        return Response({
            'msg': "Followers And Following",
            'status': status.HTTP_200_OK,
            'followers': followers_serializer.data,
            'following': following_serializer.data
        })
        


        

        

        