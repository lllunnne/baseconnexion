
import re
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required



def inscription_utilisateur(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        confirmation = request.POST.get('confirmation', '')

        # Vérifier si les champs sont vides
        if not username or not password or not confirmation:
            messages.error(request, "Tous les champs sont obligatoires.")
            return redirect("inscription")

        # Vérifier si les mots de passe correspondent
        elif password != confirmation:
            messages.error(request, "Les mots de passe ne sont pas conformes.")
            return redirect("inscription")

        # Vérifier la robustesse du mot de passe
        elif (
            len(password) < 8
            or not re.search(r'[A-Za-z]', password)
            or not re.search(r'\d', password)
            or not re.search(r'[^\w\s]', password)
        ):
            messages.error(
                request,
                "Le mot de passe doit contenir au minimum 8 caractères, "
                "avec des lettres, des chiffres et des caractères spéciaux."
            )
            return redirect("inscription")

        # Vérifier si le nom d'utilisateur existe déjà
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà.")
            return redirect("inscription")

        # Créer le compte utilisateur
        else:
            User.objects.create_user(
                username=username,
                password=password
            )

            messages.success(request, "Compte créé avec succès.")
            return redirect("connexion")

    return render(request, "inscription.html")



# CONNEXION
def connexion(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect")

    return render(request, "index.html")

@login_required(login_url="connexion")
def home(request):
     return render(request, "home.html")



# DECONNEXION
def deconnexion(request):
    logout(request)
    return redirect("connexion")



#Reinitialisation

def reinitialisation_mot_de_passe(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        confirmation = request.POST.get('confirmation', '')

        # Vérifier si les champs sont vides
        if not username or not password or not confirmation:
            messages.error(request, "Tous les champs sont obligatoires.")
            return redirect("reinitialisation_mot_de_passe")

        # Vérifier si le nom d'utilisateur existe
        try:
            user = User.objects.get(username__iexact=username)

        except User.DoesNotExist:
            messages.error(request, "Ce nom d'utilisateur n'existe pas.")
            return redirect("reinitialisation_mot_de_passe")

        # Vérifier si les mots de passe correspondent
        if password != confirmation:
            messages.error(request, "Les mots de passe ne sont pas conformes.")
            return redirect("reinitialisation_mot_de_passe")

        # Vérifier la robustesse du mot de passe
        elif (
            len(password) < 8
            or not re.search(r'[A-Za-z]', password)
            or not re.search(r'\d', password)
            or not re.search(r'[^\w\s]', password)
        ):
            messages.error(
                request,
                "Le mot de passe doit contenir au minimum 8 caractères, "
                "avec des lettres, des chiffres et des caractères spéciaux."
            )
            return redirect("reinitialisation_mot_de_passe")

        # Réinitialiser le mot de passe
        else:
            user.set_password(password)
            user.save()

            messages.success(
                request,
                "Votre mot de passe a été réinitialisé avec succès."
            )
            return redirect("connexion")

    return render(request, "reinitialisation_mot_de_passe.html")


