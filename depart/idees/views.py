# Parties B à E : les vues
from django.shortcuts import render
from idees.models import Idee
from django.db.models import Count
from django.shortcuts import get_object_or_404


def liste(request):
    idee = Idee.objects.exclude(statut=Idee.Statut.ECARTEE).select_related("auteur").annotate(nb_votes=Count("votes")).order_by("-nb_votes", "-creee_le")
    return render(request, "idees/liste.html", {"idees": idee})


def detail(request, idee_id):
    idee = get_object_or_404(Idee.objects.select_related("auteur").annotate(nb_votes=Count("votes")), id=idee_id)
    return render(request, "idees/detail.html", {"idee": idee})
    

