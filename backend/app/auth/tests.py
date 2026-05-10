from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import LoginLog


class AuthApiTests(APITestCase):
    databases = {'default', 'nosql'}

    def setUp(self):
        self.password = 'strong-test-password-123'
        self.user = get_user_model().objects.create_user(
            username='tester',
            email='tester@example.com',
            password=self.password,
        )

    def test_login_returns_tokens_and_writes_success_log(self):
        response = self.client.post(
            reverse('accounts:login'),
            {'username': self.user.username, 'password': self.password},
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

        log = LoginLog.objects.get()
        self.assertEqual(log.username, self.user.username)
        self.assertEqual(log.user_id, self.user.id)
        self.assertTrue(log.success)
        self.assertEqual(log.failure_reason, '')

    def test_login_failure_writes_failure_log(self):
        response = self.client.post(
            reverse('accounts:login'),
            {'username': self.user.username, 'password': 'wrong-password'},
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

        log = LoginLog.objects.get()
        self.assertEqual(log.username, self.user.username)
        self.assertEqual(log.user_id, self.user.id)
        self.assertFalse(log.success)
        self.assertTrue(log.failure_reason)

    def test_refresh_and_verify_accept_login_tokens(self):
        login_response = self.client.post(
            reverse('accounts:login'),
            {'username': self.user.username, 'password': self.password},
            format='json',
        )
        access = login_response.data['access']
        refresh = login_response.data['refresh']

        refresh_response = self.client.post(
            reverse('accounts:refresh'),
            {'refresh': refresh},
            format='json',
        )
        verify_response = self.client.post(
            reverse('accounts:verify'),
            {'token': access},
            format='json',
        )

        self.assertEqual(refresh_response.status_code, status.HTTP_200_OK)
        self.assertIn('access', refresh_response.data)
        self.assertEqual(verify_response.status_code, status.HTTP_200_OK)

    def test_logout_blacklists_refresh_token(self):
        login_response = self.client.post(
            reverse('accounts:login'),
            {'username': self.user.username, 'password': self.password},
            format='json',
        )
        access = login_response.data['access']
        refresh = login_response.data['refresh']

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')
        logout_response = self.client.post(
            reverse('accounts:logout'),
            {'refresh': refresh},
            format='json',
        )
        refresh_response = self.client.post(
            reverse('accounts:refresh'),
            {'refresh': refresh},
            format='json',
        )

        self.assertEqual(logout_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(refresh_response.status_code, status.HTTP_401_UNAUTHORIZED)
