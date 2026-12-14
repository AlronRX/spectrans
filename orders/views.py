from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse, HttpResponseForbidden
from equipment.models import Equipment
from .forms import OrderForm
from .models import Order

def order_form_view(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            
            # --- ОТПРАВКА ПИСЬМА ---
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
            except Exception as e:
                print(f"Ошибка отправки почты: {e}")
            # ------------------------

            messages.success(request, "✅ Спасибо! Ваша заявка успешно отправлена. Менеджер свяжется с вами.")
            return redirect('order_form')
    else:
        initial = {}
        machine_id = request.GET.get("equipment", "")
        if machine_id.isdecimal() and len(machine_id) <= 18:
            machine = Equipment.objects.filter(pk=machine_id, is_active=True).first()
            if machine:
                initial["purpose"] = machine.name
        form = OrderForm(initial=initial)

    return render(request, 'orders/order_form.html', {'form': form})

# Функция для проверки новых заявок (нужна для Части 2)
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