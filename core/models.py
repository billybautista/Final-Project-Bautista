from django.db import models


def pet_image_upload_to(instance, filename):
    return f"pets/{instance.name}/{filename}"


class Owner(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Pet(models.Model):

    PET_TYPE_CHOICES = [
        ("dog", "Dog"),
        ("cat", "Cat"),
        ("bird", "Bird"),
        ("rabbit", "Rabbit"),
        ("hamster", "Hamster"),
        ("turtle", "Turtle"),
        ("other", "Other"),
    ]

    name = models.CharField(max_length=100)
    breed = models.CharField(max_length=100, blank=True, null=True)
    pet_type = models.CharField(max_length=100, choices=PET_TYPE_CHOICES)
    chip_number = models.IntegerField(
        unique=True,
        null=True,
        blank=True,
    )
    color = models.CharField(max_length=50, blank=True, null=True)
    weight = models.CharField(max_length=20, blank=True, null=True)
    birth_date = models.DateField(
        null=True,
        blank=True,
    )
    image = models.ImageField(
        upload_to=pet_image_upload_to,
        null=True,
        blank=True,
    )

    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name="pets")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="appointments")
    date = models.DateField()
    time = models.TimeField()
    reason = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.pet.name} - {self.date} - {self.time}"
