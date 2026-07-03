from rest_framework import serializers 
from rest_framework.serializers import ModelSerializer,Serializer
from django.contrib.auth import get_user_model
from .models import Profile, StudentProfile,Category
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from core.models import School
User = get_user_model()

from .permission import check_permission
    

class LoginSerializer(TokenObtainPairSerializer):
    school_id = serializers.CharField(write_only=True)

    def validate(self, attrs):
        request = self.context.get("request")
        print("called")
        username = attrs.get("username")
        password = attrs.get("password")
        school_id = attrs.get("school_id")

        # 1️⃣ Validate School
        school = School.objects.filter(school_code=school_id).first()
        if not school:
            raise AuthenticationFailed("Invalid school ID.")

        # 2️⃣ Authenticate User
        user = authenticate(
            request=request,
            username=username,
            password=password,
            school=school,
        )

        if not user:
            raise AuthenticationFailed("Invalid credentials.")

        # 3️⃣ Check user status
        if not user.is_active:
            raise AuthenticationFailed("User account is disabled.")

        # 4️⃣ Generate tokens
        data = super().validate(attrs)

        # 5️⃣ Attach extra response data
        data.update({
            "status": "success",
            "user": {
                "id": user.id,
                "name": f"{user.first_name} {user.last_name}".strip(),
                "username": user.username,
                
            }
        })

        return data

 

class StudentProfileSerializer(ModelSerializer):
    class Meta:
        model = StudentProfile
        exclude = ['is_deleted']
        read_only_fields = ('id', 'created_at', 'updated_at', 'is_deleted', 'created_by')

    # Automatically assign current user on creation
    def create(self, validated_data):
        print("Assigning created_by user")
        validated_data['created_by'] = self.context['request'].user
        print("Created_by assigned:", validated_data['created_by'])
        return super().create(validated_data)


class UserSerializer(ModelSerializer):
    category = serializers.CharField()

    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'password', 'category', 'school', 'profile_picture')
        read_only_fields = ('id','created_at', 'updated_at', 'is_deleted', 'created_by','school', 'profile_picture')

    def create(self, validated_data):
        
        print ("validated_data",validated_data)
        category = validated_data.get('category')
        print("category",category)
        if category is None:
            raise serializers.ValidationError("Category is required")
        print("category",category)
        category_instance = Category.objects.filter(id=category).first()
        print("category_instance",category_instance)
        if not category_instance:
            raise serializers.ValidationError("Invalid category")
        print("permission check")
        permission_check = check_permission(self.context['request'].user, f"create_{category_instance.name.lower()}")
        if not permission_check:
            raise serializers.ValidationError("Insufficient permissions to create user")    
        
        school = getattr(self.context['request'].user, 'school', None)
        if school:
            validated_data['school'] = school
        password = validated_data.pop('password')
        category = validated_data.pop("category")


        user_instance = User(**validated_data)
        user_instance.category = Category.objects.get(id=category)
        user_instance.set_password(password)
        user_instance.save()
        return user_instance
    

class ProfileSerializer(ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Profile
        exclude = ['is_deleted']
        read_only_fields = ('id', 'created_at', 'updated_at',  'created_by')

    def create(self, validated_data):
        request = self.context.get('request')

        print("validated_data",validated_data)
        user_data = validated_data.pop('user')
        user_serializer = UserSerializer(data=user_data, context=self.context)
        user_serializer.is_valid(raise_exception=True)
        user = user_serializer.save(
        )

        profile = Profile.objects.create(user=user,created_by=request.user,  **validated_data)
        return profile
    
