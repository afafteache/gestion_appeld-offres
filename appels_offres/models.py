from django.db import models
from django.contrib.auth.models import User


class NatureAppelOffre(models.Model):
    id_nature = models.AutoField(primary_key=True)
    nature = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nature

    class Meta:
        db_table = 'nature_appel_offre'
        verbose_name = "Nature d'appel d'offres"


class TypeAppelOffre(models.Model):
    id_type = models.AutoField(primary_key=True)
    type = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.type

    class Meta:
        db_table = 'type_appel_offre'
        verbose_name = "Type d'appel d'offres"


class Status(models.Model):
    id_status = models.AutoField(primary_key=True)
    etat = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.etat

    class Meta:
        db_table = 'status'
        verbose_name = "Statut"


class AppelOffre(models.Model):
    id_ao = models.AutoField(primary_key=True)
    numero_ao = models.CharField(max_length=50, unique=True)
    objet = models.CharField(max_length=255)
    montant_estime = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True
    )
    date_publication = models.DateField(null=True, blank=True)
    date_limite = models.DateField(null=True, blank=True)
    statut = models.ForeignKey(
        Status, on_delete=models.PROTECT, db_column='statut_id'
    )
    type_ao = models.ForeignKey(
        TypeAppelOffre, on_delete=models.PROTECT, db_column='type_ao_id'
    )
    nature = models.ForeignKey(
        NatureAppelOffre, on_delete=models.PROTECT, db_column='nature_id'
    )
    createur = models.ForeignKey(
        User, on_delete=models.PROTECT,
        related_name='appels_crees', db_column='createur_id'
    )
    date_creation = models.DateTimeField(auto_now_add=True, null=True)
    date_modification = models.DateTimeField(auto_now=True, null=True)
    description = models.TextField(blank=True, default='')

    def __str__(self):
        return f"{self.numero_ao} - {self.objet}"

    class Meta:
        db_table = 'appel_offre'
        verbose_name = "Appel d'offres"
        ordering = ['-id_ao']


class Soumissionnaire(models.Model):
    appel_offre = models.ForeignKey(
        AppelOffre, on_delete=models.CASCADE,
        related_name='soumissionnaires'
    )
    nom_entreprise = models.CharField(max_length=200)
    montant_offre = models.DecimalField(max_digits=15, decimal_places=2)
    date_depot = models.DateField()
    est_retenu = models.BooleanField(default=False)
    observations = models.TextField(blank=True)

    def __str__(self):
        return f"{self.nom_entreprise} → {self.appel_offre.numero_ao}"

    class Meta:
        db_table = 'appels_offres_soumissionnaire'
        verbose_name = "Soumissionnaire"


class Historique(models.Model):
    appel_offre = models.ForeignKey(
        AppelOffre, on_delete=models.CASCADE,
        related_name='historique'
    )
    utilisateur = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True
    )
    action = models.CharField(max_length=255)
    date_action = models.DateTimeField(auto_now_add=True)
    details = models.TextField(blank=True)
    ancien_statut = models.CharField(max_length=20, blank=True)
    nouveau_statut = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.action} - {self.date_action}"

    class Meta:
        db_table = 'appels_offres_historique'
        ordering = ['-date_action']
        verbose_name = "Historique"