from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth import authenticate
from rest_framework.exceptions import ValidationError

class UserSignUpSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True)
    
    class Meta:
        model = CustomUser
        fields = ("username", 'email', 'password', 'password2')
        
    def validate_username(self, value):
        if len(value) <= 4:
            raise ValidationError("Username must be longer than 4!")
        
        if value[0].isdigit():
            raise ValidationError("The first element can't be integer!")
        
        if len([i for i in value if i.isdigit()]) == 0:
            raise ValidationError("Username should have at least one number!")
        
        if CustomUser.objects.filter(username=value).exists():
            raise ValidationError("This username exist!")
        
        return value
    
class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(
            request=self.context.get('request'),
            username=data.get('username'),
            password=data.get('password')
        )
        if not user:
            raise ValidationError('Xatolik')

        data['user'] = user  # pass the authenticated user forward
        return data
        
        
    
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'id',
            'first_name',
            'last_name',
            'username',
            'email',
            'phone_number',
            'photo'
        ]
