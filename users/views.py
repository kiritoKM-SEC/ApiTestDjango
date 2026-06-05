import datetime

import django.db.utils
import rest_framework.request
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.viewsets import ModelViewSet, ViewSet, GenericViewSet
from rest_framework.mixins import ListModelMixin, CreateModelMixin, RetrieveModelMixin
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework.response import Response
from .api import UserSerializer, UserCreateSerializer
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from drf_spectacular.utils import (
    extend_schema,        # <-- расширение описания эндпоинта
    OpenApiParameter,     # <-- параметры пути/запроса
    OpenApiResponse,      # <-- красивый ответ с описанием
    OpenApiExample,
    OpenApiRequest# <-- пример ответа/запроса
)


class UsersViews(ListModelMixin, CreateModelMixin, RetrieveModelMixin, GenericViewSet):
    permission_classes = [IsAuthenticated]
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @extend_schema(
        methods=['GET'] ,
        auth=[{'BearerAuth': []}],
        tags=['Users'] ,
        summary='List all users' ,
        description='Returns a list of all users. Requires authentication.' ,
        responses= {200: UserSerializer},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @extend_schema(
        tags=['Users'] ,
        summary='Get user by ID' ,
        description='Returns a single user by their ID.' ,
        responses={
            200: OpenApiResponse(
                response=UserSerializer ,
                description='User found' ,
                examples=[
                    OpenApiExample(
                        'Response Example' ,
                        value={
                            'id': 1 ,
                            'username': 'admin' ,
                            'email': 'admin@example.com' ,
                        } ,
                    )
                ] ,
            )
        } ,
    )
    def retrieve(self , request , *args , **kwargs):
        return super().retrieve(request , *args , **kwargs)

    @extend_schema(
        tags=['Users'] ,
        summary='Create a new user' ,
        description='Creates a new user.' ,
        request=UserCreateSerializer,
        responses={201: OpenApiResponse(description='User successfully created')} ,
    )
    @action(
        detail=False ,
        methods=['post'],
        url_path='create',
        permission_classes=[AllowAny]  # <-- переопределили
    )
    def create_user(self , request: rest_framework.request.Request , *args , **kwargs):
        username = request.data.get('username')
        print(username)
        email = request.data.get('email')
        password = request.data.get('password')
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            user.save()
        except django.db.utils.IntegrityError:
           return Response({"error": "User with this username already exists"}, status=403)
        except Exception as err:
            return Response({"error": str(err)} , status=403)

        return Response({"status": "create"}, status=201)

class HelloWorld(ViewSet):
    permission_classes = [AllowAny]

    @extend_schema(
        methods=['GET'],
        tags=['Basic'] ,
        summary='Get current time in UTC' ,
        description='Returns the current hour and minute in H:M format.' ,
        responses={200: OpenApiResponse(description='Current time')}
    )
    def list(self, request):
        date = datetime.datetime.now().strftime('%H:%M')
        return Response({"date": date})



class CreateUser(generics.CreateAPIView):
        permission_classes = [AllowAny]
        serializer_class = UserCreateSerializer
        queryset = User.objects.all()

class CustomTokenObtainPairView(TokenObtainPairView):

    @extend_schema(
        tags=['Auth'],
        summary='Obtain auth token',
        description='Returns access and refresh tokens.',
        request={
            'application/json': {
                'example': {
                    'username': 'admin' ,
                    'password': 'password123'
                }
            }
        } ,
        responses={
            200: {
                'example': {
                    'access': '...' ,
                    'refresh': '...'
                }
            }
        }
    )
    def post(self, request, *args, **kwargs) -> Response:
        return super().post(request, *args, **kwargs)

class CustomTokenRefreshView(TokenRefreshView):

    @extend_schema(
        tags=['Auth'],
        summary='Refresh access token',
        request={
            'application/json': {
                'example': {
                    'refresh': '...'
                }
            }
        },
        responses={
            200: {
                'example': {
                    'access': '...'
                }
            }
        }
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)
