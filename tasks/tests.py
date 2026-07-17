import datetime
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Task

User = get_user_model()

class TaskAPITests(APITestCase):
    """
    Test suite for Task REST API endpoints, validations, permissions, and filters.
    """
    def setUp(self):
        # Create users
        self.user1 = User.objects.create_user(username='user1', email='user1@example.com', password='Password123')
        self.user2 = User.objects.create_user(username='user2', email='user2@example.com', password='Password123')
        
        # Create tasks for user1
        self.task1 = Task.objects.create(
            owner=self.user1,
            title='User1 Task 1',
            description='Description for Task 1',
            status=Task.StatusChoices.PENDING,
            priority=Task.PriorityChoices.HIGH,
            due_date=datetime.date.today() + datetime.timedelta(days=2)
        )
        self.task2 = Task.objects.create(
            owner=self.user1,
            title='User1 Task 2',
            description='Description for Task 2',
            status=Task.StatusChoices.IN_PROGRESS,
            priority=Task.PriorityChoices.MEDIUM,
            due_date=datetime.date.today() + datetime.timedelta(days=5)
        )
        
        # Create task for user2
        self.task3 = Task.objects.create(
            owner=self.user2,
            title='User2 Task 3',
            description='Description for Task 3',
            status=Task.StatusChoices.COMPLETED,
            priority=Task.PriorityChoices.LOW,
            due_date=datetime.date.today() + datetime.timedelta(days=10)
        )

        # URLs
        self.list_create_url = reverse('task-list')
        self.detail_task1_url = reverse('task-detail', kwargs={'pk': self.task1.id})
        self.detail_task3_url = reverse('task-detail', kwargs={'pk': self.task3.id})

    def test_create_task_success(self):
        self.client.force_authenticate(user=self.user1)
        data = {
            'title': 'New Test Task',
            'description': 'Task details',
            'status': 'Pending',
            'priority': 'Medium',
            'due_date': str(datetime.date.today() + datetime.timedelta(days=1))
        }
        response = self.client.post(self.list_create_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], data['title'])
        # Assert owner was set to authenticated user
        self.assertEqual(response.data['owner'], self.user1.username)

    def test_create_task_past_due_date(self):
        self.client.force_authenticate(user=self.user1)
        data = {
            'title': 'Past Due Task',
            'due_date': str(datetime.date.today() - datetime.timedelta(days=1))  # Yesterday
        }
        response = self.client.post(self.list_create_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('due_date', response.data)

    def test_create_task_empty_title(self):
        self.client.force_authenticate(user=self.user1)
        data = {
            'title': ' ',
            'due_date': str(datetime.date.today() + datetime.timedelta(days=1))
        }
        response = self.client.post(self.list_create_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('title', response.data)

    def test_get_tasks_list_only_returns_own_tasks(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(self.list_create_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # User1 has 2 tasks. User2 has 1 task. Verify count is 2.
        self.assertEqual(len(response.data), 2)
        # Verify that task3 (belonging to user2) is not returned
        titles = [task['title'] for task in response.data]
        self.assertNotIn('User2 Task 3', titles)

    def test_get_single_task_owner(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(self.detail_task1_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], self.task1.title)

    def test_get_single_task_non_owner(self):
        # Authenticate as user1, but attempt to retrieve user2's task3
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(self.detail_task3_url)
        # Should return 404 Not Found to prevent leaking task existence
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_task_owner(self):
        self.client.force_authenticate(user=self.user1)
        data = {'title': 'Updated Title', 'due_date': str(self.task1.due_date)}
        response = self.client.put(self.detail_task1_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Updated Title')

    def test_update_task_non_owner(self):
        self.client.force_authenticate(user=self.user1)
        data = {'title': 'Hack Title', 'due_date': str(self.task3.due_date)}
        response = self.client.put(self.detail_task3_url, data)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_task_owner(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.delete(self.detail_task1_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Task.objects.filter(id=self.task1.id).exists())

    def test_delete_task_non_owner(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.delete(self.detail_task3_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(Task.objects.filter(id=self.task3.id).exists())

    def test_filter_tasks_by_status(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(f"{self.list_create_url}?status=Pending")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'User1 Task 1')

    def test_search_tasks_by_title(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(f"{self.list_create_url}?search=Task 2")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'User1 Task 2')
