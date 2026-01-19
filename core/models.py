from django.db import models

# Create your models here.
import uuid

# An abstract base model with a UUID primary key
class BasePrimaryKeyModel(models.Model):
    
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        auto_created=True,
        editable=False,
        unique=True,
    )

    class Meta:
        abstract = True

# An abstract base model with timestamp fields
class BaseTimestampedMixin(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

# An abstract base model with soft delete functionality
class BaseSoftDeleteMixin(models.Model):
    is_deleted = models.BooleanField(default=False)

    class Meta:
        abstract = True

# A model representing a School
class School(BasePrimaryKeyModel, BaseTimestampedMixin, BaseSoftDeleteMixin):
    name = models.CharField(max_length=50, null=False, blank=False)
    address = models.TextField(max_length=100, null=False, blank=False)
    established_date = models.DateField()
    school_code = models.CharField(max_length=6, unique=True, null=False, blank=False)
    def __str__(self):
        return self.name
    
class FinancialYear(BasePrimaryKeyModel,BaseSoftDeleteMixin):
    school = models.ForeignKey(
        School,on_delete=models.SET_NULL, related_name="school_financial",null=True
        
    )
    name = models.CharField(max_length=10,)
    start_date = models.DateField()
    end_date  = models.DateField()
    is_active = models.BooleanField(default=False)

    class Meta:
        ordering = ["-start_date"]
        unique_together = ("start_date", "end_date")

    def __str__(self):
        return self.name