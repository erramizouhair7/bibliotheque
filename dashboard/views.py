from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from books.models import Book
from reservations.models import Reservation
from loans.models import Loan
from django.utils import timezone


@login_required
def dashboard_home(request):
    if request.user.role not in ["librarian", "admin"]:
        messages.error(request, "Vous n'avez pas l'autorisation d'accéder au dashboard.")
        return redirect("home")

    total_books = Book.objects.count()
    total_reservations = Reservation.objects.count()
    available_books = Book.objects.filter(available_copies__gt=0).count()
    active_loans = Loan.objects.filter(status="ongoing").count()

    recent_reservations = Reservation.objects.order_by("-reservation_date")[:5]
    late_loans = Loan.objects.filter(
    status="ongoing",
    due_date__lt=timezone.now().date()
)

    context = {
        "total_books": total_books,
        "total_reservations": total_reservations,
        "available_books": available_books,
        "active_loans": active_loans,
        "recent_reservations": recent_reservations,
        "late_loans": late_loans,
    }

    return render(request, "dashboard/dashboard.html", context)