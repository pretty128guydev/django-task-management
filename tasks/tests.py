from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from .models import Task, Comment


User = get_user_model()


class TaskAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(username='user1', password='pass')
        self.user2 = User.objects.create_user(username='user2', password='pass')

    def test_create_task_and_assign_comment_mark_complete(self):
        # authenticate user1
        self.client.force_authenticate(self.user1)
        # create task
        res = self.client.post('/api/tasks/', {'title': 'T1', 'description': 'desc'})
        self.assertEqual(res.status_code, 201)
        task_id = res.data['id']

        # assign to user2
        res = self.client.patch(f'/api/tasks/{task_id}/', {'assigned_to_id': self.user2.id}, format='json')
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data['assigned_to']['id'], self.user2.id)

        # add comment
        res = self.client.post('/api/comments/', {'task': task_id, 'text': 'Nice work'})
        self.assertEqual(res.status_code, 201)

        # mark complete
        res = self.client.post(f'/api/tasks/{task_id}/mark_complete/')
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.data['is_completed'])
