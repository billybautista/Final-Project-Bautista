from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from .models import Profile


class SignUpForm(UserCreationForm):
    email = forms.EmailField(
        max_length=254, required=True, help_text="Requerido. Ingrese un email válido."
    )
    first_name = forms.CharField(max_length=30, required=True, help_text="Requerido.")
    last_name = forms.CharField(max_length=30, required=True, help_text="Requerido.")

    class Meta:
        model = Profile
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2",
        )


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "first_name",
            "last_name",
            "email",
            "avatar",
            "biography",
            "birth_date",
            "website",
        ]
        widgets = {
            "first_name": forms.TextInput(
                attrs={
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                }
            ),
            "last_name": forms.TextInput(
                attrs={
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                }
            ),
            "biography": forms.Textarea(
                attrs={
                    "rows": 4,
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent",
                    "placeholder": "Cuéntanos sobre ti...",
                }
            ),
            "birth_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent",
                }
            ),
            "website": forms.URLInput(
                attrs={
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent",
                    "placeholder": "https://ejemplo.com",
                }
            ),
            "avatar": forms.FileInput(
                attrs={
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                }
            ),
        }


class CustomPasswordChangeForm(PasswordChangeForm):
    pass
