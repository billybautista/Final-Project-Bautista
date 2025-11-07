from django.db import models
from django.contrib.auth.models import AbstractUser


def avatar_upload_to(instance, filename):
    return f"avatars/{instance.username}/{filename}"


class Profile(AbstractUser):

    avatar = models.ImageField(
        upload_to=avatar_upload_to, blank=True, null=True, verbose_name="Avatar"
    )
    biography = models.TextField(blank=True)
    birth_date = models.DateField(blank=True, null=True)
    website = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfiles"

    def __str__(self):
        return f"{self.username}: {self.first_name} {self.last_name}"
