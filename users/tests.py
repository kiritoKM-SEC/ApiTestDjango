from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
import datetime

class UserTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='password123', email='test@example.com')

    def test_create_user_already_exists_error_message(self):
        response = self.client.post('/base/users/create/', {'username': 'testuser', 'password': 'password123', 'email': 'test2@example.com'})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data['error'], 'User with this username already exists')

    def test_hello_world_time_format(self):
        response = self.client.get('/base/create/')
        self.assertEqual(response.status_code, 200)
        date_str = response.data['date']
        # Check if the format is H:M (HH:MM)
        try:
            datetime.datetime.strptime(date_str, '%H:%M')
        except ValueError:
            self.fail(f"Time format is not H:M: {date_str}")
