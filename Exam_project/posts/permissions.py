from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user == obj.author or request.user.is_staff
    
class IsAuthenticatedAndNotOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user != obj.author
    