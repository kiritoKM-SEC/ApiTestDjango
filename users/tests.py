from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from django.urls import reverse

class UserCreationTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', email='test@example.com', password='password123')

    def test_duplicate_username_error_message(self):
        url = '/base/users/create/'
        data = {
            'username': 'testuser',
            'email': 'new@example.com',
            'password': 'password456'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data['error'], "User with this username already exists. Please choose a different username.")
