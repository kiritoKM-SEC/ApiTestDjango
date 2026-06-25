from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
import re

class UserUXTests(APITestCase):
    def test_duplicate_user_error_message_typo(self):
        """Verify the current typo in the duplicate user error message."""
        User.objects.create_user(username='testuser', password='password123')

        url = reverse('users:users-create-user')
        data = {
            'username': 'testuser',
            'password': 'newpassword123',
            'email': 'test@example.com'
        }
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        # Corrected spelling
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        """Verify the HelloWorld response format is H:M."""
        url = reverse('users:hello-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)
        # Check if it matches HH:MM format
        self.assertTrue(re.match(r'^\d{2}:\d{2}$', response.data['date']))
