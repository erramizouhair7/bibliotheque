from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .models import Loan


@login_required
def my_loans(request):
    loans = Loan.objects.filter(student=request.user).order_by("-loan_date")
    return render(request, "loans/my_loans.html", {"loans": loans})


@login_required
def return_loan(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id, student=request.user)

    if loan.status == "returned":
        messages.warning(request, "Ce livre est déjà retourné.")
        return redirect("my_loans")

    loan.return_date = timezone.now().date()
    loan.status = "returned"
    loan.save()

    book = loan.book
    book.available_copies += 1
    book.save()

    messages.success(request, "Livre retourné avec succès.")
    return redirect("my_loans")