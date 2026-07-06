from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
import re

class UserUXTests(APITestCase):
    def test_create_duplicate_user_error_message(self):
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'password123', 'email': 'test@example.com'}

        # Create first user
        self.client.post(url, data)

        # Try to create the same user again
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        url = reverse('users:hello-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Verify format HH:MM
        self.assertTrue(re.match(r'^\d{2}:\d{2}$', response.data['date']))
