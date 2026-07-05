from django.shortcuts import render
from .models import CustomeUser
from .serializer import UserSignUpSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status

class SignUpAPI(APIView):
    def post(self, request):
        serializer = UserSignUpSerializer(data=request.data)
        
        if serializer.id_valid():
            user_data = serializer.validated_data
            user = CustomeUser.objects.create_user(**user_data)
            
            return Response({
                'message': "Signed up succesfully!",
                'status': status.HTTP_201_CREATED,
                'data': UserSignUpSerializer(user).data
            })