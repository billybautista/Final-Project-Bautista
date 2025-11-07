from django.urls import path
from .views import (
    HomeView,
    OwnersListView,
    OwnerCreateView,
    OwnerUpdateView,
    OwnerDeleteView,
    OwnerDetailView,
    PetsListView,
    PetCreateView,
    PetUpdateView,
    PetDeleteView,
    PetDetailView,
    AppointmentsListView,
    AppointmentCreateView,
    AppointmentUpdateView,
    AppointmentDeleteView,
    AppointmentDetailView,
    AboutView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    # Owners URLs
    path("propietarios/", OwnersListView.as_view(), name="owners_list"),
    path("propietarios/crear/", OwnerCreateView.as_view(), name="owner_create"),
    path("propietarios/<int:pk>/", OwnerDetailView.as_view(), name="owner_detail"),
    path("propietarios/<int:pk>/editar/", OwnerUpdateView.as_view(), name="owner_edit"),
    path(
        "propietarios/<int:pk>/eliminar/",
        OwnerDeleteView.as_view(),
        name="owner_delete",
    ),
    # Pets URLs
    path("mascotas/", PetsListView.as_view(), name="pets_list"),
    path("mascotas/crear/", PetCreateView.as_view(), name="pet_create"),
    path("mascotas/<int:pk>/", PetDetailView.as_view(), name="pet_detail"),
    path("mascotas/<int:pk>/editar/", PetUpdateView.as_view(), name="pet_edit"),
    path("mascotas/<int:pk>/eliminar/", PetDeleteView.as_view(), name="pet_delete"),
    # Appointments URLs
    path("citas/", AppointmentsListView.as_view(), name="appointments_list"),
    path("citas/crear/", AppointmentCreateView.as_view(), name="appointment_create"),
    path("citas/<int:pk>/", AppointmentDetailView.as_view(), name="appointment_detail"),
    path(
        "citas/<int:pk>/editar/",
        AppointmentUpdateView.as_view(),
        name="appointment_edit",
    ),
    path(
        "citas/<int:pk>/eliminar/",
        AppointmentDeleteView.as_view(),
        name="appointment_delete",
    ),
    # About URL
    path("about/", AboutView.as_view(), name="about"),
]
