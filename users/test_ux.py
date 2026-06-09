from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status

class UserUXTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.username = 'testuser'
        self.password = 'testpass123'
        self.email = 'test@example.com'
        User.objects.create_user(username=self.username, password=self.password, email=self.email)

    def test_duplicate_username_error_message(self):
        response = self.client.post('/base/users/create/', {
            'username': self.username,
            'password': 'newpassword',
            'email': 'new@example.com'
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "User with this username already exists. Please choose a different username.")
