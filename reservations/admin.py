from django.contrib import admin
from .models import Reservation
from django.utils.html import format_html


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("student", "book", "status", "reservation_date")
    list_filter = ("status",)
    search_fields = ("student__username", "book__title")
    def colored_status(self, obj):
        color = "green" if obj.status == "validated" else "red"
        return format_html('<span style="color: {};">{}</span>', color, obj.status)

    colored_status.short_description = "Status"