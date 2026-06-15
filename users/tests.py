from django.test import TestCase, Client
from django.contrib.auth.models import User
import json

class UserUXTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', email='test@example.com', password='password123')

    def test_duplicate_username_error_message(self):
        """Verify the error message for duplicate username has the correct spelling."""
        response = self.client.post(
            '/base/users/create/',
            data=json.dumps({
                'username': 'testuser',
                'email': 'new@example.com',
                'password': 'password123'
            }),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json(), {"error": "User with this username already exists"})

    def test_hello_world_time_format(self):
        """Verify HelloWorld endpoint returns time in H:M format."""
        response = self.client.get('/base/create/')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('date', data)
        # Check if format is HH:MM
        time_parts = data['date'].split(':')
        self.assertEqual(len(time_parts), 2)
        self.assertTrue(0 <= int(time_parts[0]) <= 23)
        self.assertTrue(0 <= int(time_parts[1]) <= 59)
