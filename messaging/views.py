from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages as django_messages
from django.utils import timezone
from .models import Message
from .forms import MessageForm


@login_required
def inbox_view(request):
    messages = Message.objects.filter(recipient=request.user)
    unread_count = messages.filter(is_read=False).count()

    context = {
        "messages": messages,
        "unread_count": unread_count,
    }
    return render(request, "messaging/inbox.html", context)


@login_required
def sent_messages_view(request):
    messages = Message.objects.filter(sender=request.user)

    return render(request, "messaging/sent.html", {"messages": messages})


@login_required
def message_detail_view(request, pk):
    message = get_object_or_404(Message, pk=pk)

    if message.sender != request.user and message.recipient != request.user:
        django_messages.error(request, "No tienes permiso para ver este mensaje.")
        return redirect("inbox")

    if message.recipient == request.user and not message.is_read:
        message.is_read = True
        message.read_at = timezone.now()
        message.save()

    return render(request, "messaging/message_detail.html", {"message": message})


@login_required
def message_create_view(request):
    if request.method == "POST":
        form = MessageForm(request.POST, user=request.user)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            django_messages.success(request, "¡Mensaje enviado exitosamente!")
            return redirect("sent_messages")
    else:
        form = MessageForm(user=request.user)

    return render(request, "messaging/message_create.html", {"form": form})


@login_required
def message_delete_view(request, pk):
    message = get_object_or_404(Message, pk=pk)

    if message.sender != request.user and message.recipient != request.user:
        django_messages.error(request, "No tienes permiso para eliminar este mensaje.")
        return redirect("inbox")

    if request.method == "POST":
        message.delete()
        django_messages.success(request, "Mensaje eliminado exitosamente.")
        return redirect("inbox")

    return render(
        request, "messaging/message_confirm_delete.html", {"message": message}
    )
