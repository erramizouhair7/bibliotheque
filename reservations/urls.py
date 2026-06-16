from django.urls import path
from .views import create_reservation, my_reservations, cancel_reservation

urlpatterns = [
    path("create/<int:book_id>/", create_reservation, name="create_reservation"),
    path("mine/", my_reservations, name="my_reservations"),
    path("cancel/<int:reservation_id>/", cancel_reservation, name="cancel_reservation"),
]