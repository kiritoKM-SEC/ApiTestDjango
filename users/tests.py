from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth.models import User
import re

class UserUXTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        if not User.objects.filter(username='testuser').exists():
            self.user = User.objects.create_user(username='testuser', password='password123')
        else:
            self.user = User.objects.get(username='testuser')

    def test_create_duplicate_user_error_message(self):
        url = reverse('users:users-create-user')
        response = self.client.post(url, {'username': 'testuser', 'password': 'newpassword123', 'email': 'test@example.com'})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_format(self):
        url = reverse('users:hello-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertIn('date', response.data)
        self.assertTrue(re.match(r'^\d{2}:\d{2}$', response.data['date']))
