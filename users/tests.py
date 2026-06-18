from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
import datetime

class UserTests(APITestCase):
    def test_create_user_already_exists_error_spelling(self):
        """
        Test that the error message for an existing user has the correct spelling.
        """
        User.objects.create_user(username='testuser', password='password123')
        # URL for UsersViews.create_user is /base/users/create/
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'newpassword123', 'email': 'test@example.com'}
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        """
        Test that HelloWorld returns the time in H:M format.
        """
        # URL for HelloWorld is /base/create/ (basename='hello')
        url = reverse('users:hello-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)

        # Verify it matches H:M format
        time_str = response.data['date']
        try:
            datetime.datetime.strptime(time_str, '%H:%M')
        except ValueError:
            self.fail(f"Time format {time_str} is not H:M")
