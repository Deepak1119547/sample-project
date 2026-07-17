from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwner
from .filters import TaskFilter

class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet for handling all Task operations (CRUD, filtering, search, ordering).
    Ensures that tasks are secure and owned by the requesting user.
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    
    filter_backends = (DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter)
    filterset_class = TaskFilter
    search_fields = ('title',)
    ordering_fields = ('created_at', 'due_date')
    ordering = ('created_at',)  # Default ordering

    def get_queryset(self):
        """
        Ensure that the user can only see their own tasks.
        """
        # Safe-guarding: If user is not authenticated, return empty queryset
        if not self.request.user.is_authenticated:
            return Task.objects.none()
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        """
        Automatically set the owner field of the task to the current user.
        """
        serializer.save(owner=self.request.user)
