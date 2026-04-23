from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('livres/', views.liste_livres, name='liste_livres'),
    path('reserver/<int:livre_id>/', views.reserver_livre, name='reserver_livre'),
    path('mes-reservations/', views.mes_reservations, name='mes_reservations'),
    path('mes-emprunts/', views.mes_emprunts, name='mes_emprunts'),

    path('dashboard/', views.dashboard_bibliothecaire, name='dashboard_bibliothecaire'),
    path('valider-reservation/<int:reservation_id>/', views.valider_reservation, name='valider_reservation'),
    path('retirer-livre/<int:reservation_id>/', views.retirer_livre, name='retirer_livre'),
    path('retourner-livre/<int:emprunt_id>/', views.retourner_livre, name='retourner_livre'),
    path('livres-non-rendus/', views.livres_non_rendus, name='livres_non_rendus'),
]