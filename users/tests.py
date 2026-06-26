from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status

class UserTests(APITestCase):
    def test_create_user_duplicate_username(self):
        User.objects.create_user(username='testuser', password='password123')
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'newpassword123', 'email': 'test@example.com'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        url = reverse('users:hello-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)
        # Check if format is HH:MM
        import re
        self.assertTrue(re.match(r'^\d{2}:\d{2}$', response.data['date']))
