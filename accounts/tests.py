
from django.test import TestCase
from .models import User

class UserModelTest(TestCase):
	def test_create_user_with_role(self):
		user = User.objects.create_user(username='testuser', password='testpass', role=User.ENGINEER)
		self.assertEqual(user.role, User.ENGINEER)
		self.assertTrue(user.check_password('testpass'))
