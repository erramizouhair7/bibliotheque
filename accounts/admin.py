from django.contrib import admin
from .models import User, StudentProfile, LibrarianProfile


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "role")
    list_filter = ("role",)
    search_fields = ("username", "email")


@admin.register(StudentProfile)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("user", "matricule", "filiere")


@admin.register(LibrarianProfile)
class LibrarianAdmin(admin.ModelAdmin):
    list_display = ("user", "code_bibliothecaire")