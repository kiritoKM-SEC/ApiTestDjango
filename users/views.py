import datetime
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from .api import UserSerializer, UserCreateSerializer


class UsersViews(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = User.objects.all()
    serializer_class = UserSerializer

class HelloWorld(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        date = datetime.datetime.now().strftime('%H:%M')
        return Response({"date": date})

class CreateUser(generics.CreateAPIView):
        permission_classes = [AllowAny]
        serializer_class = UserCreateSerializer
        queryset = User.objects.all()


