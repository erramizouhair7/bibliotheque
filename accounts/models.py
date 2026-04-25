from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ("student", "Étudiant"),
        ("librarian", "Bibliothécaire"),
        ("admin", "Administrateur"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="student_profile")
    matricule = models.CharField(max_length=30, unique=True)
    filiere = models.CharField(max_length=100)
    niveau = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username


class LibrarianProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="librarian_profile")
    code_bibliothecaire = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.user.username