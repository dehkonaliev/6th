from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from rest_framework.viewsets import ViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import SignUpSerializer


class SignUpAPI(APIView):
    def post(self, request):
        serializer = SignUpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        token, created = Token.objects.get_or_create(user=user)
        
        return Response({
            'msg': "Signed in successfully",
            'status': status.HTTP_200_OK,
            'user-data': serializer.validated_data
        })