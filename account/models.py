from django.db import models
from core.models import BasePrimaryKeyModel, BaseTimestampedMixin, BaseSoftDeleteMixin
from django.contrib.auth.models import AbstractUser,Group
from .constants import UserRole
from .utils import generate_unique_id




class Permission(BasePrimaryKeyModel):
    name = models.CharField(max_length=30, unique=True)
    description = models.TextField()
    def __str__(self):
        return self.name
    

class Category(BasePrimaryKeyModel):
    name = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name


class DefaultCategoryPermission(BasePrimaryKeyModel, BaseTimestampedMixin):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='default_permissions')
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, related_name='category_permissions')

    class Meta:
        unique_together = ('category', 'permission')

    def __str__(self):
        return f"{self.category.name} - {self.permission.name}"
    
class User(AbstractUser, BasePrimaryKeyModel, BaseTimestampedMixin, BaseSoftDeleteMixin):
    email = models.EmailField(unique=True, null=False, blank=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, related_name='users')
    school = models.ForeignKey(
        "core.School",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="users",
    )
    profile_picture = models.URLField(blank=True, null=True)
    def __str__(self):
        return self.email or self.username
    

class CustomUserPermission(BasePrimaryKeyModel, BaseTimestampedMixin):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='custom_permissions')
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, related_name='user_permissions')
    is_allowed = models.BooleanField(default=True)


    class Meta:
        unique_together = ('user', 'permission')

    def __str__(self):
        return f"{self.user.email} - {self.permission.name}"

    

class UniqueIDMixin(models.Model):
    attendence_id = models.CharField(max_length=12, unique=True, editable=False)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.attendence_id:
            while True:
                new_id = generate_unique_id()
                if not type(self).objects.filter(attendence_id=new_id).exists():
                    self.attendence_id = new_id
                    break
        super().save(*args, **kwargs)

class Profile(BasePrimaryKeyModel, BaseTimestampedMixin, BaseSoftDeleteMixin,UniqueIDMixin):
    user = models.OneToOneField(User, on_delete=models.SET_NULL,related_name='profile', null=True)
    
    phone_number = models.CharField(max_length=10, blank=False, null=False)
    secondary_phone_number = models.CharField(max_length=10, blank=True, null=True)
    current_address = models.TextField(blank=False, null=False, max_length=100)
    permanent_address = models.TextField(blank=False, null=False, max_length=100)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL,related_name='profile_created_by',null=True)

    # this is for parent profile
    suppotive_name = models.CharField(max_length=30, blank=True, null=True)
    occupation = models.CharField(max_length=20, blank=True, null=True)

    # this is for teacher profile
    subject_specialization = models.CharField(max_length=30, blank=True, null=True)
    qaulification = models.CharField(max_length=30, blank=True, null=True)

    # this is for driver profile
    license_number = models.CharField(max_length=20, blank=True, null=True)
    vehicle_number = models.CharField(max_length=15, blank=True, null=True)

 

    
class StudentProfile(BasePrimaryKeyModel, BaseTimestampedMixin, BaseSoftDeleteMixin, UniqueIDMixin):
    parent = models.ForeignKey(User, on_delete=models.SET_NULL,related_name='student_gardian', null=True)
    first_name = models.CharField(max_length=20, blank=False, null=False)
    last_name = models.CharField(max_length=20, blank=True, null=True)
    father_name = models.CharField(max_length=30, blank=False, null=False)
    mother_name = models.CharField(max_length=30, blank=False, null=False)
    date_of_birth = models.DateField(blank=False, null=False)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL,related_name='student_created_by', null=True)

    def __str__(self):
        return f"Student: {self.first_name} {self.last_name}"