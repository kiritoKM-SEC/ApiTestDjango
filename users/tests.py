from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
import datetime

class UserUXTests(APITestCase):
    def test_create_user_already_exists_error_message(self):
        """Test that the error message for an already existing user is spelled correctly."""
        User.objects.create_user(username='testuser', password='password123', email='test@example.com')
        url = reverse('users:users-create-user')
        data = {
            'username': 'testuser',
            'password': 'password456',
            'email': 'another@example.com'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        """Test that the HelloWorld view returns the time in HH:MM format."""
        url = reverse('users:hello-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)

        # Verify the format is HH:MM
        time_str = response.data['date']
        try:
            datetime.datetime.strptime(time_str, '%H:%M')
        except ValueError:
            self.fail(f"Time format '{time_str}' is not HH:MM")
