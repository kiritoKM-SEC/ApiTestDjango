from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
import datetime

class UserTests(APITestCase):
    def test_create_user_already_exists_error_message(self):
        """
        Ensure the error message for an existing user is spelled correctly.
        """
        User.objects.create_user(username='testuser', password='password123')
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'newpassword123', 'email': 'test@example.com'}
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        """
        Ensure HelloWorld returns time in HH:MM format.
        """
        url = reverse('users:hello-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)

        # Verify format HH:MM
        date_str = response.data['date']
        try:
            datetime.datetime.strptime(date_str, '%H:%M')
        except ValueError:
            self.fail(f"Time format is not HH:MM: {date_str}")
