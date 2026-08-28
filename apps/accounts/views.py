from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ConnexionForm, CreationUtilisateurForm, InscriptionForm

User = get_user_model()
superuser_required = user_passes_test(lambda u: u.is_authenticated and u.is_superuser)


def inscription(request):
    """Création d'un nouveau compte utilisateur."""
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        register_form = InscriptionForm(request.POST)
        if register_form.is_valid():
            user = register_form.save()
            login(request, user)
            messages.success(request, f"Bienvenue {user.first_name}, votre compte a été créé avec succès.")
            return redirect("dashboard")
    else:
        register_form = InscriptionForm()

    return render(request, "accounts/auth.html", {
        "login_form": ConnexionForm(),
        "register_form": register_form,
        "active": "register",
        "next": request.GET.get("next", ""),
    })


def connexion(request):
    """Connexion d'un utilisateur existant."""
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        login_form = ConnexionForm(request.POST)
        if login_form.is_valid():
            user = authenticate(
                request,
                username=login_form.cleaned_data["username"],
                password=login_form.cleaned_data["password"],
            )
            if user is not None:
                login(request, user)
                next_url = request.POST.get("next") or request.GET.get("next") or "dashboard"
                return redirect(next_url)
            login_form.add_error(None, "Identifiant ou mot de passe incorrect.")
    else:
        login_form = ConnexionForm()

    return render(request, "accounts/auth.html", {
        "login_form": login_form,
        "register_form": InscriptionForm(),
        "active": "login",
        "next": request.GET.get("next", ""),
    })


@login_required
def deconnexion(request):
    """Déconnexion de l'utilisateur courant."""
    logout(request)
    messages.info(request, "Vous avez été déconnecté.")
    return redirect("connexion")


# ---------------------------------------------------------------- Gestion des utilisateurs (superuser only)

@superuser_required
def utilisateurs_liste(request):
    utilisateurs = User.objects.all().order_by("-date_joined")
    return render(request, "accounts/utilisateurs_liste.html", {"utilisateurs": utilisateurs})


@superuser_required
def utilisateur_creer(request):
    if request.method == "POST":
        form = CreationUtilisateurForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f"Le compte « {user.username} » a été créé avec succès.")
            return redirect("utilisateurs-liste")
    else:
        form = CreationUtilisateurForm()

    return render(request, "generic_form.html", {
        "form": form,
        "page_title": "Nouvel utilisateur",
        "page_subtitle": "Créer un compte et lui attribuer des droits d'accès",
        "cancel_url": reverse("utilisateurs-liste"),
    })


@superuser_required
def utilisateur_basculer_statut(request, pk):
    """Active/désactive un compte (empêche la connexion sans le supprimer)."""
    utilisateur = get_object_or_404(User, pk=pk)
    if utilisateur == request.user:
        messages.error(request, "Vous ne pouvez pas désactiver votre propre compte.")
        return redirect("utilisateurs-liste")
    utilisateur.is_active = not utilisateur.is_active
    utilisateur.save()
    etat = "activé" if utilisateur.is_active else "désactivé"
    messages.success(request, f"Le compte « {utilisateur.username} » a été {etat}.")
    return redirect("utilisateurs-liste")