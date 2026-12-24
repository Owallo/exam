# Parties B à E : les vues
from django.shortcuts import render
from idees.models import Idee
from django.db.models import Count
from django.shortcuts import get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_POST

def liste(request):
    idee = Idee.objects.exclude(statut=Idee.Statut.ECARTEE).select_related("auteur").annotate(nb_votes=Count("votes")).order_by("-nb_votes", "-creee_le")
    return render(request, "idees/liste.html", {"idees": idee})


def detail(request, idee_id):
    idee = get_object_or_404(Idee.objects.select_related("auteur").annotate(nb_votes=Count("votes")), id=idee_id)
    return render(request, "idees/detail.html", {"idee": idee})
    
@login_required
def proposer(request):
    if request.method == "POST":
        titre= request.POST.get("titre").strip()
        description= request.POST.get("description").strip()
        auteur=request.user

        if len(titre) < 5:
            return render(request, "idees/formulaire.html", {"erreur": "Le titre doit faire au moins 5 caractères."})
    
        new_idee = Idee.objects.create(titre=titre,description=description,auteur=auteur)
        messages.success(request, "L'idée a été créée avec succès.")
        return redirect("idees:detail", idee_id=new_idee.pk)
        
    return render(request, "idees/formulaire.html")

@login_required
@require_POST
def voter(request, idee_id):
    if request.method =="POST":
        idee = get_object_or_404(Idee.objects.select_related("auteur"), id=idee_id)

        if idee.auteur == request.user:
            return render(request, "idees/detail.html", {"idee": idee}, status=403)
        
        if idee.votes.filter(votant=request.user).exists():
            messages.error(request, "Vous avez déjà voté !")
            return redirect("idees:detail", idee_id=idee.pk)
        
        idee.votes.create(votant=request.user)
        return redirect("idees:detail", idee_id=idee.pk)