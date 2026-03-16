from urllib import request

from rest_framework.generics import GenericAPIView
# Create your views here.
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import LoginSerializer, ProfileSerializer,StudentProfileSerializer,UserSerializer
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from rest_framework import status
from core.response import error_response, success_response
from .models import  StudentProfile, Profile, Category
from rest_framework.throttling import AnonRateThrottle
from .permission import get_user_permissions,check_permission
from rest_framework.pagination import PageNumberPagination
from rest_framework import serializers 
from django.db.models.functions import Concat
from django.db.models import Value
from rest_framework.permissions import IsAuthenticated
from django.db.models import Value
from django.db.models.functions import Concat, Coalesce

User = get_user_model()

class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


         
class CheckUsernameAPIView(APIView):
    throttle_classes = [AnonRateThrottle]
    def get(self, request):
        username = request.query_params.get('username',)
        if not username:
            return error_response("Username parameter is required", status.HTTP_400_BAD_REQUEST)
        
        username = username.strip().lower()
        exists = User.objects.filter(username=username).exists()
        return success_response({"username": username, "available": not exists}, status.HTTP_200_OK)

class  GetMyPermissionAPIView(APIView):
    def get(self, request):
        user = request.user
        if not user.is_authenticated:
            return error_response("User is not authenticated", status.HTTP_401_UNAUTHORIZED)
        
        permissions = get_user_permissions(user)

        return success_response(data={"permissions": permissions},status= status.HTTP_200_OK)

class BaseProfileCreateView(GenericAPIView):
    profile_name = ""
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return success_response(data=serializer.data, message=f"{self.profile_name} created successfully.", status=status.HTTP_201_CREATED)

class UserProfileView(BaseProfileCreateView):
    serializer_class= ProfileSerializer
    profile_name= "User profile"
    pagination_class = PageNumberPagination
    queryset = Profile.objects.all()

    def get(self, request):
        user = request.user
        if not user.is_authenticated:
            return error_response("User is not authenticated", status.HTTP_401_UNAUTHORIZED)
        categoryName = request.query_params.get('category_name',)
        if not categoryName:
            return error_response("Name parameter is required", status.HTTP_400_BAD_REQUEST)
        
        name = request.query_params.get('name', None)
        number= request.query_params.get('number', None)
        email= request.query_params.get('email', None)
        
        permission_check = check_permission(user, f"view_{categoryName.lower()}")
        if not permission_check:
            raise serializers.ValidationError("Insufficient permissions to view user")    

        category_instance = Category.objects.filter(name__iexact=categoryName).first()
        if not category_instance:  
            return error_response("Invalid category name.", status.HTTP_400_BAD_REQUEST)
        
        queryset = self.get_queryset()

        queryset = queryset.filter(
            user__category=category_instance,
            user__school=user.school
        )

        # optional filters
        if name:
            queryset = queryset.annotate(
                full_name=Concat(
                    'user__first_name',
                    Value(' '),
                    'user__last_name'
                )
            ).filter(full_name__icontains=name)

        if email:
            queryset = queryset.filter(user__email__icontains=email)

        if number:
            queryset = queryset.filter(user__profile__phone_number__istartswith=number)
        # profile = Profile.objects.filter(user__category=category_instance, user__school=user.school)
        # if not profile.exists():
        #     return error_response(f"No profile found for category: {name}.", status.HTTP_404_NOT_FOUND)

        paginator = self.pagination_class()
        paginator.page_size = 20   # 👈 view-level page size

        page = paginator.paginate_queryset(queryset, request)
        serializer = self.get_serializer(page, many=True)

        return paginator.get_paginated_response(serializer.data)



class StudentProfileView(BaseProfileCreateView):
    serializer_class = StudentProfileSerializer
    queryset = StudentProfile.objects.all()
    profile_name = "Student Profile"



class SearchUserAPIView(APIView):
    throttle_classes = [AnonRateThrottle]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        searchQuery = request.query_params.get('searchQuery',) 
        if not searchQuery:
            return error_response("name parameter is required", status.HTTP_400_BAD_REQUEST)
        
        searchQueryName =  searchQuery.isdigit() if "" else searchQuery.strip().lower()
        print(searchQueryName)
        # searchQueryNumber = searchQuery.isdigit() if searchQuery.strip().lower() else "" it is developed later, if we want to search by number also
        user= request.user
        if(user.category.name.lower() != "parent"):
            users = User.objects.annotate(full_name=Concat('first_name', Value(' '), 'last_name')).filter(full_name__icontains=searchQueryName,school=user.school).exclude(id=user.id)
            print(users)
            usersSerializer = UserSerializer(users, many=True)
            return success_response(data=usersSerializer.data,status= status.HTTP_200_OK)
        
        
        users = User.objects.annotate(full_name=Concat('first_name', Value(' '), 'last_name')).filter(full_name__icontains=searchQueryName,school=user.school).exclude(category__name__iexact="parent").exclude(id=user.id)
        usersSerializer = UserSerializer(users, many=True)
        return success_response(data=usersSerializer.data, status=status.HTTP_200_OK)
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from django.core.files.storage import default_storage
import os

class UploadProfilePictureAPIView(APIView):

    def post(self, request):

        file = request.FILES.get("file")

        if not file:
            return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)

        # Allow only PNG or JPG
        allowed_types = ["image/png", "image/jpeg"]

        # Allowed extensions
        allowed_ext = [".png", ".jpg", ".jpeg"]

        ext = os.path.splitext(file.name)[1].lower()

        if file.content_type not in allowed_types or ext not in allowed_ext:
            return Response(
                {"error": "Only PNG or JPG images are allowed"},
                status=status.HTTP_400_BAD_REQUEST
            )


        # Save file in media/profile
        path = default_storage.save(f"profile/{file.name}", file)
        print("file path", path)
        # Create full URL
        file_url = request.build_absolute_uri(settings.MEDIA_URL + path)
        User.objects.filter(id=request.user.id).update(profile_picture=settings.MEDIA_URL+path)


        return success_response({"url": file_url}, message="Profile picture uploaded successfully", status=status.HTTP_200_OK)


        
    
class MyProfileView(APIView):
    def get(self, request):
        user = request.user
        if not user.is_authenticated:
            return error_response("User is not authenticated", status=status.HTTP_401_UNAUTHORIZED)
        
        serializer = UserSerializer(user)
        return success_response(serializer.data, status=status.HTTP_200_OK)