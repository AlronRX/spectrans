from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import OrderForm

def order_form_view(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Спасибо! Ваша заявка успешно отправлена. Менеджер свяжется с вами в течение 15 минут.")
            return redirect('order_form')
        else:
            # ВОТ ЭТА СТРОЧКА ВЫВЕДЕТ ОШИБКУ В ТЕРМИНАЛ
            print("!!! ОШИБКИ ФОРМЫ !!!:", form.errors) 
    else:
        form = OrderForm()

    return render(request, 'orders/order_form.html', {'form': form})