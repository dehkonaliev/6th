from rest_framework.exceptions import ValidationError
from rest_framework import status, serializers
from django.contrib.auth import authenticate
from rest_framework.permissions import AllowAny
from .models import CustomUser
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response


class SignUpSerializer(serializers.ModelSerializer):
    
    password = serializers.CharField(write_only=True)
    conf_password = serializers.CharField(write_only=True)
    id = serializers.CharField(read_only=True)
    photo = serializers.ImageField(required=False)
    
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'photo', 'password', 'conf_password']
        
    def validate_email(self, value):
        if CustomUser.objects.filter(email=value).exists():
            raise ValidationError({
                'msg': 'A user wit this email exists!',
                'status': status.HTTP_400_BAD_REQUEST,
            })
            
        return value
            
    def validate_username(self, value):
        if CustomUser.objects.filter(username=value).exists():
            raise ValidationError({
                'msg': 'A user wit this username exists!',
                'status': status.HTTP_400_BAD_REQUEST,
            })
            
        if value[0].isdigit():
            raise ValidationError({
                'msg': 'Username cannot start with a digit!',
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        if len(value) < 3:
            raise ValidationError({
                'msg': 'Username must contain at least 3 elements!',
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        return value
            
    def validate(self, attrs):
        if attrs.get('password') != attrs.get('conf_password'):
            raise ValidationError({
                'msg': "Confirm password doesn't match",
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        return attrs
            
    def create(self, validated_data):
        validated_data.pop('conf_password')
        password = validated_data.pop('password')
        user = CustomUser(**validated_data)
        user.set_password(password)
        user.save()
        
        return user
    
    def to_representation(self, instance):
        return super().to_representation(instance)
        

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate_username(self, value):                
            if value[0].isdigit():
                raise ValidationError({
                    'msg': 'Username cannot start with a digit!',
                    'status': status.HTTP_400_BAD_REQUEST
                })
                
            if len(value) < 3:
                raise ValidationError({
                    'msg': 'Username must contain at least 3 elements!',
                    'status': status.HTTP_400_BAD_REQUEST
                })
                
            return value
        
    def validate(self, attrs):
        password = attrs.get('password')
        username = attrs.get('username')
        
        user = authenticate(username=username, password=password)
        if not CustomUser.objects.filter(username=username).exists():
            raise ValidationError({
                'msg': "A user with this username does not exist!",
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        if not user:
            raise ValidationError({
                'msg': 'Password or username is invalid!',
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        refresh = RefreshToken.for_user(user)
        access_token = refresh.access_token
        
        attrs['user'] = user
        attrs['refresh'] = str(refresh)
        attrs['access'] = str(access_token)
        return attrs
    
    def to_representation(self, instance):        
        return {
            'msg': 'Logged In!',
            'status': status.HTTP_200_OK,
            'user': {
                'id': instance['user'].id,
                'username': instance['user'].username,
            },
            'refresh': instance['refresh'],
            'access': instance['access'],
        }
            
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'photo']
        read_only_fields = ['id']
    
    def validate_email(self, value):
        if CustomUser.objects.filter(email=value).exists():
            raise ValidationError({
                'msg': 'A user wit this email exists!',
                'status': status.HTTP_400_BAD_REQUEST,
            })
            
        return value
            
    def validate_username(self, value):
        if CustomUser.objects.filter(username=value).exists():
            raise ValidationError({
                'msg': 'A user wit this username exists!',
                'status': status.HTTP_400_BAD_REQUEST,
            })
            
        if value[0].isdigit():
            raise ValidationError({
                'msg': 'Username cannot start with a digit!',
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        if len(value) < 3:
            raise ValidationError({
                'msg': 'Username must contain at least 3 elements!',
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        return value
    
    def update(self, instance, validated_data):
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.username = validated_data.get('username', instance.username)
        instance.photo = validated_data.get('photo', instance.photo)
        instance.email = validated_data.get('email', instance.email)
        
        instance.save()
        
        return instance 
    
class FollowSerializer(serializers.Serializer):
    id = serializers.CharField()
    username = serializers.CharField()
    photo = serializers.CharField()
    
    class Meta:
        fields = ['id', 'username', 'photo']
        

    

    
