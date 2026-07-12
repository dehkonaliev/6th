from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrAdmin(BasePermission):
    def has_object_permission(self, request, view, object):
        return request.user.is_staff or request.user == object.user
    
class IsAdminPermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_staff