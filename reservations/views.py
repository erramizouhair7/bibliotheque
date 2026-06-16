from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, get_object_or_404, render
from django.utils import timezone
from datetime import timedelta
from loans.models import Loan
from books.models import Book
from .models import Reservation


@login_required
@login_required
def create_reservation(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    if book.available_copies <= 0:
        messages.error(request, "Livre non disponible.")
        return redirect("book_detail", book_id=book.id)

    reservation = Reservation.objects.create(
        student=request.user,
        book=book,
        status="validated"
    )

    Loan.objects.create(
        student=request.user,
        book=book,
        due_date=timezone.now().date() + timedelta(days=7),
        status="ongoing"
    )

    book.available_copies -= 1
    book.save()

    messages.success(request, "Livre réservé avec succès.")

    return redirect("my_reservations")

@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(student=request.user).order_by("-reservation_date")
    return render(request, "reservations/my_reservations.html", {"reservations": reservations})
@login_required
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(
        Reservation,
        id=reservation_id,
        student=request.user
    )

    if reservation.status in ["cancelled", "expired"]:
        messages.warning(request, "Cette réservation est déjà annulée ou expirée.")
        return redirect("my_reservations")

    reservation.status = "cancelled"
    reservation.save()

    book = reservation.book
    book.available_copies += 1
    book.save()

    messages.success(request, "Réservation annulée avec succès.")
    return redirect("my_reservations")