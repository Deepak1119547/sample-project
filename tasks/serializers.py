import datetime
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer for Task model CRUD operations.
    Includes validation for the due date.
    """
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Task
        fields = (
            'id', 'owner', 'title', 'description', 
            'status', 'priority', 'due_date', 
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'owner', 'created_at', 'updated_at')

    def validate_due_date(self, value):
        """
        Check that the due date is not in the past.
        """
        if value < datetime.date.today():
            raise serializers.ValidationError("Due date cannot be in the past.")
        return value

    def validate_title(self, value):
        """
        Validate title length and empty checks.
        """
        if not value.strip():
            raise serializers.ValidationError("Title is required and cannot be empty.")
        if len(value) > 100:
            raise serializers.ValidationError("Title cannot exceed 100 characters.")
        return value
