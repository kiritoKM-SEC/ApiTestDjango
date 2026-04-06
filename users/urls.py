from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'users'

router = DefaultRouter()
router.register(r'users', views.UsersViews, basename='users')
router.register(r'create',  views.HelloWorld, basename='hello')
urlpatterns = router.urls
