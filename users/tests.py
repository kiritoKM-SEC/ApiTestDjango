from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
import datetime

class UserUXTests(APITestCase):
    def test_create_user_duplicate_username_error_message(self):
        User.objects.create_user(username='testuser', password='password123')
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'password456', 'email': 'test@example.com'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        url = reverse('users:hello-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

        # Verify it matches H:M format (e.g. 14:30)
        time_str = response.data['date']
        try:
            datetime.datetime.strptime(time_str, '%H:%M')
        except ValueError:
            self.fail(f"Time {time_str} is not in %H:%M format")
