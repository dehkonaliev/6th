from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import CustomUser

class SignUpSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    password = serializers.CharField(write_only=True, required=True)
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'password', 'password2']
        
    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"Password": "Password fields didn't match"})
        
        validate_password(data['password2'])
        return data
        
    def validate_email(self, email):
        if CustomUser.objects.filter(email=email).exists():
            raise serializers.ValidationError({'email': "A user with this email is already exists in the base"})
        
        return email
    
    def create(self, validated_data):
        validated_data.pop('password2')
        
        user = CustomUser.objects.create_user(validated_data)
                
        return user
        
    