from django.urls import path
from .views import (
    inbox_view,
    sent_messages_view,
    message_detail_view,
    message_create_view,
    message_delete_view,
)

urlpatterns = [
    path("inbox/", inbox_view, name="inbox"),
    path("sent/", sent_messages_view, name="sent_messages"),
    path("message/<int:pk>/", message_detail_view, name="message_detail"),
    path("message/new/", message_create_view, name="message_create"),
    path("message/<int:pk>/delete/", message_delete_view, name="message_delete"),
]
