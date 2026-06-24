from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User

class UserUXTests(APITestCase):
    def test_create_user_duplicate_username_error_spelling(self):
        """
        Test that the error message for an existing username is spelled correctly.
        """
        User.objects.create_user(username='testuser', email='test@example.com', password='password123')

        url = '/base/users/create/'
        data = {
            'username': 'testuser',
            'email': 'new@example.com',
            'password': 'password123'
        }
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        """
        Test that the HelloWorld view returns time in H:M format.
        """
        url = '/base/create/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)
        # Check if format is HH:MM
        self.assertRegex(response.data['date'], r'^\d{2}:\d{2}$')
