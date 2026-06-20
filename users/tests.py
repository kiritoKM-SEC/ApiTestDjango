from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
import datetime

class UserTests(APITestCase):
    def test_create_user_duplicate_username_typo(self):
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'password123', 'email': 'test@example.com'}
        self.client.post(url, data, format='json')
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        url = reverse('users:hello-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)
        # Check if format is H:M
        try:
            datetime.datetime.strptime(response.data['date'], '%H:%M')
        except ValueError:
            self.fail(f"Time format is not H:M: {response.data['date']}")
