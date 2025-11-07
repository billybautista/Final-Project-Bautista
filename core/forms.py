from django import forms
from .models import Owner, Pet, Appointment


class OwnerForm(forms.ModelForm):
    class Meta:
        model = Owner
        fields = ["name", "email", "phone"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Nombre"}),
            "email": forms.EmailInput(attrs={"placeholder": "email"}),
            "phone": forms.TextInput(attrs={"placeholder": "celular"}),
        }


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = [
            "name",
            "breed",
            "pet_type",
            "owner",
            "chip_number",
            "color",
            "weight",
            "birth_date",
            "image",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Nombre"}),
            "breed": forms.TextInput(attrs={"placeholder": "Raza"}),
            "chip_number": forms.NumberInput(attrs={"placeholder": "Número de Chip"}),
            "color": forms.TextInput(attrs={"placeholder": "Color"}),
            "weight": forms.TextInput(attrs={"placeholder": "Peso"}),
            "birth_date": forms.DateInput(attrs={"type": "date"}),
            "image": forms.FileInput(attrs={"accept": "image/*"}),
        }


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["pet", "date", "time", "reason"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "time": forms.TimeInput(attrs={"type": "time"}),
            "reason": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Motivo de la cita"}
            ),
        }
