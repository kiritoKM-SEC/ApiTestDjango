from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
import datetime

class UserUXTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.create_url = '/base/users/create/'
        self.hello_url = '/base/create/'

    def test_duplicate_user_error_message_spelling(self):
        # Create initial user
        User.objects.create_user(username='testuser', email='test@example.com', password='password123')

        # Try to create same user again
        response = self.client.post(self.create_url, {
            'username': 'testuser',
            'email': 'test2@example.com',
            'password': 'password456'
        })

        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        response = self.client.get(self.hello_url)
        self.assertEqual(response.status_code, 200)

        date_str = response.data['date']
        # Verify format H:M (HH:MM)
        try:
            datetime.datetime.strptime(date_str, '%H:%M')
        except ValueError:
            self.fail(f"Time format {date_str} does not match HH:MM")
