from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta

from .models import Livre, Reservation, Emprunt


def home(request):
    return render(request, 'gestion/home.html')


@login_required
def liste_livres(request):
    livres = Livre.objects.all()
    return render(request, 'gestion/livre_list.html', {'livres': livres})


@login_required
def reserver_livre(request, livre_id):
    livre = get_object_or_404(Livre, id=livre_id)

    if livre.exemplaires_disponibles <= 0:
        messages.error(request, "Ce livre n'est pas disponible.")
        return redirect('liste_livres')

    deja_reserve = Reservation.objects.filter(
        etudiant=request.user,
        livre=livre,
        statut__in=['en_attente', 'validee']
    ).exists()

    if deja_reserve:
        messages.warning(request, "Vous avez déjà réservé ce livre.")
        return redirect('liste_livres')

    Reservation.objects.create(
        etudiant=request.user,
        livre=livre,
        statut='en_attente'
    )

    messages.success(request, "Réservation effectuée avec succès.")
    return redirect('mes_reservations')


@login_required
def mes_reservations(request):
    reservations = Reservation.objects.filter(etudiant=request.user).order_by('-date_reservation')
    return render(request, 'gestion/mes_reservations.html', {'reservations': reservations})


@login_required
def mes_emprunts(request):
    emprunts = Emprunt.objects.filter(etudiant=request.user).order_by('-date_emprunt')
    return render(request, 'gestion/mes_emprunts.html', {'emprunts': emprunts})


def est_bibliothecaire(user):
    return user.is_staff


@user_passes_test(est_bibliothecaire)
def dashboard_bibliothecaire(request):
    reservations = Reservation.objects.all().order_by('-date_reservation')
    emprunts = Emprunt.objects.all().order_by('-date_emprunt')
    non_rendus = Emprunt.objects.filter(date_retour_effective__isnull=True)

    return render(request, 'gestion/dashboard_bibliothecaire.html', {
        'reservations': reservations,
        'emprunts': emprunts,
        'non_rendus': non_rendus,
    })


@user_passes_test(est_bibliothecaire)
def valider_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)

    if reservation.livre.exemplaires_disponibles <= 0:
        messages.error(request, "Aucun exemplaire disponible.")
        return redirect('dashboard_bibliothecaire')

    reservation.statut = 'validee'
    reservation.save()

    messages.success(request, "Réservation validée.")
    return redirect('dashboard_bibliothecaire')


@user_passes_test(est_bibliothecaire)
def retirer_livre(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)

    if reservation.statut != 'validee':
        messages.error(request, "La réservation doit être validée d'abord.")
        return redirect('dashboard_bibliothecaire')

    livre = reservation.livre

    if livre.exemplaires_disponibles <= 0:
        messages.error(request, "Livre non disponible.")
        return redirect('dashboard_bibliothecaire')

    Emprunt.objects.create(
        etudiant=reservation.etudiant,
        livre=livre,
        reservation=reservation,
        date_emprunt=timezone.now().date(),
        date_retour_prevue=timezone.now().date() + timedelta(days=7),
        statut='en_cours'
    )

    livre.exemplaires_disponibles -= 1
    livre.save()

    reservation.statut = 'terminee'
    reservation.save()

    messages.success(request, "Le livre a été retiré avec succès.")
    return redirect('dashboard_bibliothecaire')


@user_passes_test(est_bibliothecaire)
def retourner_livre(request, emprunt_id):
    emprunt = get_object_or_404(Emprunt, id=emprunt_id)

    if emprunt.date_retour_effective is not None:
        messages.warning(request, "Ce livre a déjà été retourné.")
        return redirect('dashboard_bibliothecaire')

    emprunt.date_retour_effective = timezone.now().date()
    emprunt.statut = 'retourne'
    emprunt.save()

    livre = emprunt.livre
    livre.exemplaires_disponibles += 1
    livre.save()

    messages.success(request, "Livre retourné avec succès.")
    return redirect('dashboard_bibliothecaire')


@user_passes_test(est_bibliothecaire)
def livres_non_rendus(request):
    emprunts = Emprunt.objects.filter(date_retour_effective__isnull=True)

    for emprunt in emprunts:
        if emprunt.est_en_retard():
            emprunt.statut = 'en_retard'
            emprunt.save()

    return render(request, 'gestion/livres_non_rendus.html', {'emprunts': emprunts})