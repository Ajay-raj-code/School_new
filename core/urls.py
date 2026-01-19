from django.urls import path
from .views import SchoolView, FinancialYearView
urlpatterns = [
    path('school/', SchoolView.as_view(), name='school_detail'),
    path('financialyear/',FinancialYearView.as_view(),name='financial_year')
]
