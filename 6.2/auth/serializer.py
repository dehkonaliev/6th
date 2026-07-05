from rest_framework import serializers
from .models import CustomeUser
from django.contrib.auth import authenticate
from rest_framework.exceptions import ValidationError

class UserSignUpSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True)
    
    class Meta:
        model = CustomeUser
        fields = ("username", 'email', 'password', 'password2')
        
    def validate_username(self, value):
        if len(value) <= 4:
            raise ValidationError("Username must be longer than 4!")
        
        if value[0].isdigit():
            raise ValidationError("The first element can't be integer!")
        
        if CustomeUser.objects.filter(username=value).exists():
            raise ValidationError("This username exist!")
        
        
        return value