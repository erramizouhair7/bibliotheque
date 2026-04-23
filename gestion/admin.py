from django.contrib import admin
from .models import Livre, Reservation, Emprunt


@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'isbn', 'categorie', 'exemplaires_total', 'exemplaires_disponibles')
    search_fields = ('titre', 'auteur', 'isbn')


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'livre', 'date_reservation', 'statut')
    list_filter = ('statut',)
    search_fields = ('etudiant__username', 'livre__titre')


@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'livre', 'date_emprunt', 'date_retour_prevue', 'date_retour_effective', 'statut')
    list_filter = ('statut',)
    search_fields = ('etudiant__username', 'livre__titre')