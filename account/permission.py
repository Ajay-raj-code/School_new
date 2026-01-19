# accounts/permissions.py
from rest_framework.permissions import BasePermission
from .constants import UserRole
from rest_framework import serializers 
from .models import CustomUserPermission, Permission, DefaultCategoryPermission
class CanCreateUser(BasePermission):

    CREATE_RULES = {
        UserRole.IT_TEAM: {
            UserRole.DIRECTOR,
            UserRole.MANAGER,
            UserRole.ADMIN_DEPARTMENT,
            UserRole.TEACHER,
            UserRole.PARENT,
            UserRole.DRIVER,
        },
        UserRole.DIRECTOR: {
            UserRole.MANAGER,
            UserRole.ADMIN_DEPARTMENT,
            UserRole.TEACHER,
            UserRole.PARENT,
            UserRole.DRIVER,
        },
        UserRole.MANAGER: {
            UserRole.ADMIN_DEPARTMENT,
            UserRole.TEACHER,
            UserRole.PARENT,
            UserRole.DRIVER,
        },
        UserRole.ADMIN_DEPARTMENT: {
            UserRole.PARENT,
        },
    }

    def has_permission(self, request, view):
        if request.method != "POST":
            return True

        if not request.user.is_authenticated:
            return False

        target_role = request.data.get("category")
        if not target_role:
            return False

        allowed = self.CREATE_RULES.get(
            request.user.category,
            set()
        )

        return target_role in allowed


def check_permission(user, permission_name):
    if not user.is_authenticated:
        return serializers.ValidationError("User is not authenticated")
    print("checking permission for", permission_name)
    permission = Permission.objects.filter(name=permission_name).first()
    if not permission:
        return serializers.ValidationError("Permission does not exist")
    
    custom_permission = CustomUserPermission.objects.filter(
        user=user, permission=permission
    ).first()
    # Check custom permissions first
    
    default_permission = DefaultCategoryPermission.objects.filter(
        category=user.category, permission=permission
    ).first()

    if custom_permission is not None or default_permission is not None:
        return True
    else:
        return False


def get_user_permissions(user):
    if not user.is_authenticated:
        return serializers.ValidationError("User is not authenticated")
    
    custom_permissions = CustomUserPermission.objects.filter(user=user).values_list('permission__name', flat=True)
    default_permissions = DefaultCategoryPermission.objects.filter(
        category=user.category
    ).values_list('permission__name', flat=True)


    all_permissions = set(custom_permissions).union(set(default_permissions))
    return list(all_permissions)