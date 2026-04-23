from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=150)
    isbn = models.CharField(max_length=20, unique=True)
    categorie = models.CharField(max_length=100)
    exemplaires_total = models.PositiveIntegerField(default=1)
    exemplaires_disponibles = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.titre


class Reservation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('validee', 'Validée'),
        ('annulee', 'Annulée'),
        ('terminee', 'Terminée'),
    ]

    etudiant = models.ForeignKey(User, on_delete=models.CASCADE)
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE)
    date_reservation = models.DateTimeField(default=timezone.now)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')

    def __str__(self):
        return f"{self.etudiant.username} - {self.livre.titre}"


class Emprunt(models.Model):
    STATUT_CHOICES = [
        ('en_cours', 'En cours'),
        ('retourne', 'Retourné'),
        ('en_retard', 'En retard'),
    ]

    etudiant = models.ForeignKey(User, on_delete=models.CASCADE)
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE)
    reservation = models.ForeignKey(Reservation, on_delete=models.SET_NULL, null=True, blank=True)
    date_emprunt = models.DateField(default=timezone.now)
    date_retour_prevue = models.DateField()
    date_retour_effective = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_cours')

    def est_en_retard(self):
        return self.date_retour_effective is None and timezone.now().date() > self.date_retour_prevue

    def __str__(self):
        return f"{self.etudiant.username} - {self.livre.titre}"