import django_filters
from .models import Task

class TaskFilter(django_filters.FilterSet):
    """
    Custom FilterSet to filter Tasks by status, priority, and due date.
    Supports iexact (case-insensitive exact) lookups for status and priority.
    """
    status = django_filters.CharFilter(field_name='status', lookup_expr='iexact')
    priority = django_filters.CharFilter(field_name='priority', lookup_expr='iexact')
    due_date = django_filters.DateFilter(field_name='due_date')

    class Meta:
        model = Task
        fields = ['status', 'priority', 'due_date']
