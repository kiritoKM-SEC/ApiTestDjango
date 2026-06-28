from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
import datetime

class UserTests(APITestCase):
    def test_create_user_already_exists(self):
        """
        Ensure we get the correct error message when creating a user that already exists.
        """
        User.objects.create_user(username='testuser', password='password123')
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'password456', 'email': 'test@example.com'}
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data, {"error": "User with this username already exists"})

    def test_hello_world_time_format(self):
        """
        Ensure HelloWorld returns the time in the correct HH:MM format.
        """
        url = reverse('users:hello-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)

        # Verify the format HH:MM
        time_str = response.data['date']
        try:
            datetime.datetime.strptime(time_str, '%H:%M')
        except ValueError:
            self.fail(f"Time format is incorrect: {time_str}")
