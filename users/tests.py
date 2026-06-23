from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth.models import User
import datetime

class UserTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_user_duplicate_username_error_message(self):
        User.objects.create_user(username='testuser', password='password123')
        url = '/base/users/create/'
        data = {'username': 'testuser', 'password': 'password456', 'email': 'test@example.com'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        url = '/base/create/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertIn('date', response.data)
        # Check if it matches H:M format
        try:
            datetime.datetime.strptime(response.data['date'], '%H:%M')
        except ValueError:
            self.fail(f"Date format is not H:M, got {response.data['date']}")

        expected_time = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M')
        self.assertEqual(response.data['date'], expected_time)
