from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """
    Разрешение для активных пользователей
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_active

    def has_object_permission(self, request, view, obj):
        return request.user and request.user.is_active
