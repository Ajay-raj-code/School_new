from django.contrib import admin

# Register your models here.
from .models import Permission,StudentProfile, Category, DefaultCategoryPermission, User, CustomUserPermission
admin.site.register(Permission)
admin.site.register(Category)
admin.site.register(DefaultCategoryPermission)
admin.site.register(User)   
admin.site.register(CustomUserPermission)
admin.site.register(StudentProfile)

admin.register()