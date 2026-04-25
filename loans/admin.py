from django.contrib import admin
from .models import Loan


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ("student", "book", "loan_date", "due_date", "status")
    list_filter = ("status",)
    search_fields = ("student__username", "book__title")