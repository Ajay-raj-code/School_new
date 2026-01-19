from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404
from .response import success_response, error_response

from .models import School
from .serializers import SchoolSerializer , FinancialSerializer


class SchoolView(GenericAPIView):
    serializer_class = SchoolSerializer
    queryset = School.objects.all()

    # this is allowing only admin users to create school entries
    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAdminUser()]
        return [IsAuthenticated()]

    def get(self, request):
        school_code = getattr(request.user, "school_code", None)

        if not school_code:
            return error_response(message="User does't have any school id.", status=status.HTTP_400_BAD_REQUEST)

        school = get_object_or_404(self.get_queryset(),school_code=school_code)

        serializer = self.get_serializer(school)
        return Response(serializer.data,status=status.HTTP_200_OK)

    
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return success_response(data=serializer.data, message="School created successfully.", status=status.HTTP_201_CREATED)

class FinancialYearView(GenericAPIView):
    serializer_class = FinancialSerializer
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return success_response(data=serializer.data, message= "Financial Year created successfully.", status=status.HTTP_201_CREATED)
