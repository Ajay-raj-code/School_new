from django.db import models

class UserRole(models.TextChoices):
    IT_TEAM = 'it_team', 'IT Team'
    DIRECTOR = 'director', 'Director'
    MANAGER = 'manager', 'Manager'
    ADMIN_DEPARTMENT = 'admin_department', 'Admin Department'
    TEACHER = 'teacher', 'Teacher'
    DRIVER = 'driver', 'Driver'
    PARENT = 'parent', 'Parent'

