from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token
from .models import Conversation

class OwnershipTests(APITestCase):
    def setUp(self):
        User=get_user_model()
        self.one=User.objects.create_user(username='one',password='long-password-123')
        self.two=User.objects.create_user(username='two',password='long-password-123')
        self.conversation=Conversation.objects.create(user=self.one,title='Private')
        self.client.force_authenticate(self.two)
    def test_user_cannot_read_another_users_conversation(self):
        response=self.client.get(f'/api/conversations/{self.conversation.id}/')
        self.assertEqual(response.status_code,404)
