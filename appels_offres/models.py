from django.db import models
from django.contrib.auth.models import User


class NatureAppelOffre(models.Model):
    id_nature = models.AutoField(primary_key=True)
    nature = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'nature_appel_offre'

    def __str__(self):
        return self.nature


class TypeAppelOffre(models.Model):
    id_type = models.AutoField(primary_key=True)
    type = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'type_appel_offre'

    def __str__(self):
        return self.type


class Status(models.Model):
    id_status = models.AutoField(primary_key=True)
    etat = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'status'

    def __str__(self):
        return self.etat


class AppelOffre(models.Model):
    id_ao = models.AutoField(primary_key=True)
    numero_ao = models.CharField(max_length=50, unique=True)
    objet = models.CharField(max_length=255)
    montant_estime = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    statut = models.ForeignKey(Status, on_delete=models.PROTECT, db_column='statut_id')
    type_ao = models.ForeignKey(TypeAppelOffre, on_delete=models.PROTECT, db_column='type_ao_id')
    nature = models.ForeignKey(NatureAppelOffre, on_delete=models.PROTECT, db_column='nature_id')
    createur = models.ForeignKey(User, on_delete=models.PROTECT, db_column='createur_id', related_name='ao_crees')

    class Meta:
        db_table = 'appel_offre'
        ordering = ['-id_ao']

    def __str__(self):
        return f"{self.numero_ao} — {self.objet}"