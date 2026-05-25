from django.urls import path
from .views import my_loans, return_loan

urlpatterns = [
    path("mine/", my_loans, name="my_loans"),
    path("return/<int:loan_id>/", return_loan, name="return_loan"),
]