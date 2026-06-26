from rest_framework import permissions


class OwnerOrReadOnly(permissions.BasePermission):
    """Чтение — всем, запись/удаление — только владельцу объекта."""

    def has_permission(self, request, view):
        return (
            request.method in permissions.SAFE_METHODS
            or request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        return (
            request.method in permissions.SAFE_METHODS
            or obj.owner == request.user
        )
