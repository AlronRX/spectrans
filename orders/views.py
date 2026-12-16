import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import BadHeaderError, send_mail
from django.http import HttpResponseForbidden, JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache

from equipment.models import Equipment
from services.models import Service

from .forms import OrderForm
from .models import Order

logger = logging.getLogger(__name__)


def notify_manager(order):
    subject = f"Новая заявка с сайта от {order.name}"
    message = (
        f"Поступила новая заявка!\n\n"
        f"👤 Клиент: {order.name}\n"
        f"📞 Телефон: {order.phone}\n"
        f"✉️ Email: {order.email}\n"
        f"🛠 Услуга: {order.service or 'Не указана'}\n"
        f"Дата начала аренды: {order.duration or 'Не указана'}\n"
        f"📍 Объект: {order.location}\n"
        f"🎯 Цель: {order.purpose}\n"
        f"💬 Комментарий: {order.comment}\n"
    )
    try:
        send_mail(
            subject, message,
            settings.DEFAULT_FROM_EMAIL,
            ['spectrans_ykt28@mail.ru'],
            fail_silently=False,
        )
    except (OSError, BadHeaderError):
        logger.exception("Ошибка отправки уведомления по заявке %s", order.pk)


@never_cache
def order_form_view(request):
    initial = {}
    machine = None
    machine_id = request.GET.get("equipment", "")
    if machine_id.isdecimal() and len(machine_id) <= 18:
        machine = Equipment.objects.filter(pk=machine_id, is_active=True).first()
        if machine:
            initial["purpose"] = machine.name
    if slug := request.GET.get("service"):
        initial["service"] = Service.objects.filter(slug=slug, is_active=True).first()

    form = OrderForm(request.POST if request.method == "POST" else None, initial=initial)
    if form.is_valid():
        purpose = form.cleaned_data["purpose"]
        if machine and machine.name not in purpose:
            form.cleaned_data["purpose"] = f"{machine.name}. {purpose}".rstrip()
        order, created = Order.objects.get_or_create(
            submission_id=form.cleaned_data["submission"],
            defaults={field: form.cleaned_data[field] for field in OrderForm.Meta.fields},
        )
        if created:
            notify_manager(order)
        messages.success(request, "Заявка принята")
        return redirect("order_form")
    return render(request, "orders/order_form.html", {"form": form, "machine": machine})


def check_new_orders(request):
    if not request.user.is_staff or not request.user.has_perm("orders.view_order"):
        return HttpResponseForbidden()
    new_orders = Order.objects.filter(status='new').order_by('-created_at')
    count = new_orders.count()
    if count > 0:
        latest = new_orders.first()
        return JsonResponse({
            'count': count,
            'latest_name': latest.name,
            'latest_phone': latest.phone,
            'latest_service': str(latest.service) if latest.service else "Не указана"
        })
    return JsonResponse({'count': 0})
