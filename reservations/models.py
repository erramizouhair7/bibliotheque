from django.db import models
from django.utils import timezone
from accounts.models import User
from books.models import Book


class Reservation(models.Model):
    STATUS_CHOICES = (
        ("pending", "En attente"),
        ("validated", "Validée"),
        ("cancelled", "Annulée"),
        ("expired", "Expirée"),
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="reservations",
        limit_choices_to={"role": "student"},
    )
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="reservations")
    reservation_date = models.DateTimeField(auto_now_add=True)
    expiration_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    def __str__(self):
        return f"{self.student.username} - {self.book.title}"