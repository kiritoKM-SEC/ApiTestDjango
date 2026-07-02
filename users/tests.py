from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User

class UserTests(APITestCase):
    def test_create_user_already_exists_error_message(self):
        """Ensure the error message for an existing user is spelled correctly."""
        User.objects.create_user(username='testuser', email='test@example.com', password='password123')
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'email': 'test2@example.com', 'password': 'password456'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")
