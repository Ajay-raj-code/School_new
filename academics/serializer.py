from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from .models import Section , Standard,StudentAcademicYear
from account.permission import check_permission
class SectionSerializer(ModelSerializer):
    class Meta:
        model = Section
        exclude = ['is_deleted']
        read_only_fields = ('id', 'is_deleted', )
   
    def create(self, validated_data):
        permission = check_permission(self.context['request'].user, "create_section")

        if not permission:
            raise serializers.ValidationError("Insufficient permissions to create user")    

        return super().create(validated_data)


class StandardSerializer(ModelSerializer):
    class Meta:
        model = Standard
        exclude = ['is_deleted']
        read_only_fields = ('id', 'is_deleted', "school")

    def create(self, validated_data):
        permission = check_permission(self.context['request'].user, "create_standard")

        if not permission:
            raise serializers.ValidationError("Insufficient permissions to create user")    
        
        school = getattr(self.context['request'].user, 'school', None)
        if school:
            validated_data['school'] = school

        return super().create(validated_data)
 

class StudentAcademicSerializer(ModelSerializer):
    class Meta:
        model = StudentAcademicYear
        exclude = ['is_deleted']
        read_only_fields = ('id', 'is_deleted', )
   
    def create(self, validated_data):
        permission = check_permission(self.context['request'].user, "create_student_academic_year")

        if not permission:
            raise serializers.ValidationError("Insufficient permissions to create user")    
        school = getattr(self.context['request'].user, 'school', None)
        if school:
            validated_data['school'] = school
        return super().create(validated_data)

        
            
    