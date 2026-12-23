from django.db import models  # noqa: F401
from django.conf import settings


# Partie A : les modèles Idee et Vote
class Idee (models.Model):
    class Statut(models.TextChoices):
        PROPOSEE = "proposee", "Proposée"
        RETENUE = "retenue","Retenue"
        ECARTEE = "ecartee","Écartée"

    titre = models.CharField(max_length=120)
    description = models.TextField(blank=False)
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="idees")
    creee_le = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(default=Statut.PROPOSEE, choices=Statut.choices)

    class Meta :
        permissions = [
            ("moderer_idee","Permission modéré une idée")
        ]

    def __str__(self):
            return self.titre

class Vote(models.Model):
    idee = models.ForeignKey(Idee, on_delete=models.PROTECT, related_name="votes")
    votant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="votes")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["votant","idee"],
                name="Une même personne ne peut voter qu'un eseule fois pour une idee"
            )
        ]
