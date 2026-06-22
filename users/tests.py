from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
import datetime

class UXTests(APITestCase):
    def test_user_already_exists_error(self):
        User.objects.create_user(username='testuser', password='password123')
        url = reverse('users:users-create-user')
        data = {'username': 'testuser', 'password': 'password123', 'email': 'test@example.com'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.data['error'], "User with this username already exists")

    def test_hello_world_time_format(self):
        url = reverse('users:hello-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('date', response.data)
        time_str = response.data['date']
        datetime.datetime.strptime(time_str, '%H:%M')
