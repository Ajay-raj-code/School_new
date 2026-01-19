from .models import School, FinancialYear
from rest_framework import serializers
from  account.permission import check_permission

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        exclude = ['is_deleted']
        read_only_fields = ['id', 'created_at', 'updated_at']

        def validate_school_code(self, value):
            if len(value) != 6 or not value.isalnum():
                raise serializers.ValidationError("School code must be exactly 6 alphanumeric characters.")
            return value
        
class FinancialSerializer(serializers.ModelSerializer):
    class Meta:
        model = FinancialYear
        exclude=  ['is_deleted']
        read_only_fields   =  ['id']
        
    def create(self, validated_data):
        permission_check = check_permission(self.context['request'].user, "create_financial_year")
        if not permission_check:
            raise serializers.ValidationError("Insufficient permissions to create user")
        return super().create(validated_data)