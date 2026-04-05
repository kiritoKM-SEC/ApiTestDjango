from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('users/', views.UsersViews.as_view(), name='users'),
    path('hello/', views.HelloWorld.as_view(), name='hello'),
    path('create/', views.CreateUser.as_view(), name='create')
]