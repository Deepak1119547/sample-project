from rest_framework import permissions

class IsOwner(permissions.BasePermission):
    """
    Custom permission class to ensure that only the owner of a task 
    can view or modify it.
    """

    def has_object_permission(self, request, view, obj):
        """
        Check if the requesting user is the owner of the object.
        """
        # Authenticated user check is already handled by IsAuthenticated,
        # but as a safeguard, return False if there's no user.
        if not request.user or not request.user.is_authenticated:
            return False

        # Verify that the task's owner is the logged-in user.
        return obj.owner == request.user
