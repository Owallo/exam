from django.urls import path  # noqa: F401
from . import views 

app_name = "idees"

# Parties B à E : les routes, avec les noms donnés dans l'énoncé
urlpatterns = [
    path("", views.liste, name="liste"),
    path("idees/<int:idee_id>/", views.detail, name="detail"),
    path("idees/<int:idee_id>/voter/", views.voter, name="voter"),
    path("idees/<int:idee_id>/statut/", views.statut, name="statut"),
    path("idees/nouvelle/", views.proposer, name="proposer"),
    path("moderation/", views.moderation, name="moderation"),
]
