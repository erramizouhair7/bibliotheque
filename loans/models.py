from django.db import models
from django.utils import timezone
from accounts.models import User
from books.models import Book


class Loan(models.Model):
    STATUS_CHOICES = (
        ("ongoing", "En cours"),
        ("returned", "Rendu"),
        ("late", "En retard"),
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="loans",
        limit_choices_to={"role": "student"},
    )
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="loans")
    loan_date = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="ongoing")

    @property
    def is_late(self):
        return self.status == "ongoing" and self.due_date < timezone.now().date()

    def __str__(self):
        return f"{self.student.username} - {self.book.title}"