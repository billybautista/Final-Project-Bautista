from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    TemplateView,
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
)
from django.urls import reverse_lazy
from .forms import OwnerForm, PetForm, AppointmentForm
from .models import Owner, Pet, Appointment


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "core/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_owners"] = Owner.objects.count()
        context["total_pets"] = Pet.objects.count()
        context["total_appointments"] = Appointment.objects.count()
        context["upcoming_appointments"] = Appointment.objects.all().order_by(
            "date", "time"
        )[:3]
        return context


class OwnersListView(LoginRequiredMixin, ListView):
    model = Owner
    template_name = "core/owners.html"
    context_object_name = "owners"
    ordering = ["-created_at"]

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get("q", "")
        if query:
            queryset = queryset.filter(name__icontains=query) | queryset.filter(
                email__icontains=query
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "")
        return context


class OwnerCreateView(LoginRequiredMixin, CreateView):
    model = Owner
    form_class = OwnerForm
    template_name = "core/owner_create.html"
    success_url = reverse_lazy("owners_list")


class OwnerUpdateView(LoginRequiredMixin, UpdateView):
    model = Owner
    form_class = OwnerForm
    template_name = "core/owner_edit.html"
    success_url = reverse_lazy("owners_list")


class OwnerDeleteView(LoginRequiredMixin, DeleteView):
    model = Owner
    template_name = "core/owner_delete.html"
    success_url = reverse_lazy("owners_list")


class OwnerDetailView(LoginRequiredMixin, DetailView):
    model = Owner
    template_name = "core/owner_detail.html"
    context_object_name = "owner"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["pets"] = self.get_object().pets.all()
        return context


class PetsListView(LoginRequiredMixin, ListView):
    model = Pet
    template_name = "core/pets.html"
    context_object_name = "pets"
    ordering = ["-created_at"]

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get("q", "")
        if query:
            queryset = queryset.filter(name__icontains=query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "")
        return context


class PetCreateView(LoginRequiredMixin, CreateView):
    model = Pet
    form_class = PetForm
    template_name = "core/pet_create.html"
    success_url = reverse_lazy("pets_list")


class PetUpdateView(LoginRequiredMixin, UpdateView):
    model = Pet
    form_class = PetForm
    template_name = "core/pet_edit.html"
    success_url = reverse_lazy("pets_list")


class PetDeleteView(LoginRequiredMixin, DeleteView):
    model = Pet
    template_name = "core/pet_delete.html"
    success_url = reverse_lazy("pets_list")


class PetDetailView(LoginRequiredMixin, DetailView):
    model = Pet
    template_name = "core/pet_detail.html"
    context_object_name = "pet"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["appointments"] = (
            self.get_object().appointments.all().order_by("-date", "-time")
        )
        return context


class AppointmentsListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = "core/appointments.html"
    context_object_name = "appointments"
    ordering = ["-date", "-time"]

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get("q", "")
        if query:
            queryset = queryset.filter(pet__name__icontains=query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "")
        return context


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "core/appointments_create.html"
    success_url = reverse_lazy("appointments_list")


class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "core/appointment_edit.html"
    success_url = reverse_lazy("appointments_list")


class AppointmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = "core/appointment_delete.html"
    success_url = reverse_lazy("appointments_list")


class AppointmentDetailView(LoginRequiredMixin, DetailView):
    model = Appointment
    template_name = "core/appointment_detail.html"
    context_object_name = "appointment"


class AboutView(TemplateView):
    template_name = "core/about.html"
