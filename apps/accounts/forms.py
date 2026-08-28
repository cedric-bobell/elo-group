from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()


class InscriptionForm(UserCreationForm):
    """Formulaire d'inscription : ajoute prénom, nom et email au formulaire standard Django."""

    first_name = forms.CharField(
        label="Prénom", max_length=150, required=True,
        widget=forms.TextInput(attrs={"placeholder": "Prénom"}),
    )
    last_name = forms.CharField(
        label="Nom", max_length=150, required=True,
        widget=forms.TextInput(attrs={"placeholder": "Nom"}),
    )
    email = forms.EmailField(
        label="Adresse e-mail", required=True,
        widget=forms.EmailInput(attrs={"placeholder": "nom@elo-group.com"}),
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")
        widgets = {
            "username": forms.TextInput(attrs={"placeholder": "Identifiant"}),
        }

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Un compte existe déjà avec cette adresse e-mail.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class ConnexionForm(forms.Form):
    """Formulaire de connexion simple (identifiant + mot de passe)."""

    username = forms.CharField(
        label="Identifiant",
        widget=forms.TextInput(attrs={"placeholder": "Identifiant", "autofocus": True}),
    )
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={"placeholder": "Mot de passe"}),
    )


class CreationUtilisateurForm(UserCreationForm):
    """Formulaire réservé aux superutilisateurs pour créer de nouveaux comptes,
    avec la possibilité d'attribuer directement les droits staff / superutilisateur."""

    first_name = forms.CharField(label="Prénom", max_length=150, required=True)
    last_name = forms.CharField(label="Nom", max_length=150, required=True)
    email = forms.EmailField(label="Adresse e-mail", required=True)
    is_staff = forms.BooleanField(
        label="Accès à l'administration Django (/admin/)", required=False,
    )
    is_superuser = forms.BooleanField(
        label="Superutilisateur (tous les droits, y compris gestion des autres comptes)",
        required=False,
    )

    class Meta:
        model = User
        fields = (
            "username", "first_name", "last_name", "email",
            "password1", "password2", "is_staff", "is_superuser",
        )

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Un compte existe déjà avec cette adresse e-mail.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        user.is_staff = self.cleaned_data["is_staff"] or self.cleaned_data["is_superuser"]
        user.is_superuser = self.cleaned_data["is_superuser"]
        if commit:
            user.save()
        return user