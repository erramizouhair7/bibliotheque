from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from reservations.models import Reservation
from .forms import RegisterForm
from loans.models import Loan
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.role = "student"
            user.save()

            login(request, user)
            messages.success(request, "Compte créé avec succès.")
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
    else:
        form = AuthenticationForm()

    form.fields["username"].widget.attrs.update({
        "placeholder": "Entrez votre email ou nom d'utilisateur",
        "autocomplete": "username",
    })

    form.fields["password"].widget.attrs.update({
        "placeholder": "Entrez votre mot de passe",
        "autocomplete": "current-password",
    })

    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, "Connexion réussie.")
        return redirect("home")

    return render(request, "accounts/login.html", {"form": form})

def logout_view(request):
    logout(request)
    messages.success(request, "Déconnexion réussie.")
    return redirect("home")



@login_required
def profile_view(request):
    reservations_count = Reservation.objects.filter(student=request.user).count()
    loans_count = Loan.objects.filter(student=request.user).count()
    active_loans_count = Loan.objects.filter(student=request.user, status="ongoing").count()

    context = {
        "reservations_count": reservations_count,
        "loans_count": loans_count,
        "active_loans_count": active_loans_count,
    }

    return render(request, "accounts/profile.html", context)