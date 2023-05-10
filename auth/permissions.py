from rest_framework import permissions
from rest_framework.permissions import BasePermission
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken


class IsOwner(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    """

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsTokenValid(permissions.IsAuthenticated):
    def has_permission(self, request, view):
        user_id = request.user.id
        is_allowed_user = True
        # token = request.META.get('HTTP_AUTHORIZATION')
        query = OutstandingToken.objects.filter(user=user_id)
        for i in query:
            if BlacklistedToken.objects.filter(token=i):
                is_allowed_user = False
            else:
                is_allowed_user = True
        return is_allowed_user
