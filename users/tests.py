from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
import re

class UserUXTests(APITestCase):
    def test_create_user_duplicate_username_error_message(self):
        """Verify the error message spelling when creating a duplicate user."""
        User.objects.create_user(username='testuser', password='password123')
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'newpassword123', 'email': 'test@example.com'}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data.get('error'), "User with this username already exists")

    def test_hello_world_time_format(self):
        """Verify that HelloWorld returns time in HH:MM format."""
        url = reverse('users:hello-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        date_str = response.data.get('date')
        self.assertTrue(re.match(r'^\d{2}:\d{2}$', date_str), f"Format {date_str} does not match HH:MM")
