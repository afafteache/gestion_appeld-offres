from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profil(models.Model):
    ROLE_CHOICES = [
        ('administrateur', 'Administrateur'),
        ('directeur',      'Directeur'),
        ('fonctionnaire',  'Fonctionnaire'),
    ]
    user      = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profil')
    role      = models.CharField(max_length=20, choices=ROLE_CHOICES, default='fonctionnaire')
    telephone = models.CharField(max_length=20, blank=True)
    est_actif = models.BooleanField(default=True)

    class Meta:
        db_table = 'profil'
        verbose_name = "Profil utilisateur"

    def __str__(self):
        return f"{self.user.get_full_name()} [{self.get_role_display()}]"

    def is_admin(self):
        return self.role == 'administrateur'

    def is_directeur(self):
        return self.role == 'directeur'

    def is_fonctionnaire(self):
        return self.role == 'fonctionnaire'


@receiver(post_save, sender=User)
def creer_profil(sender, instance, created, **kwargs):
    if created:
        Profil.objects.create(user=instance)

@receiver(post_save, sender=User)
def sauvegarder_profil(sender, instance, **kwargs):
    if hasattr(instance, 'profil'):
        instance.profil.save()