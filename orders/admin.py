from django.contrib import admin
from django.utils.html import format_html
from django.utils.timesince import timesince
from django.utils import timezone
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # 1. КОЛОНКИ В СПИСКЕ
    # Заменили обычную дату на нашу функцию time_since_created
    list_display = (
        'id', 
        'name', 
        'phone', 
        'email', 
        'service', 
        'location',      
        'status', 
        'time_since_created'  # <--- Наша новая колонка
    )
    
    # 2. ФИЛЬТРЫ СБОКУ
    list_filter = ('status', 'service', 'created_at')
    
    # 3. ПОИСК
    search_fields = ('name', 'phone', 'email', 'location', 'purpose')
    
    # 4. РЕДАКТИРОВАНИЕ СТАТУСА ПРЯМО В ТАБЛИЦЕ
    list_editable = ('status',)
    
    # 5. КРАСИВАЯ КАРТОЧКА ЗАЯВКИ
    fieldsets = (
        ('Информация о клиенте', {
            'fields': ('name', 'phone', 'email')
        }),
        ('Детали заявки', {
            'fields': ('service', 'location', 'purpose', 'duration')
        }),
        ('Дополнительно', {
            'fields': ('comment', 'status', 'consent', 'created_at')
        }),
    )
    
    # 6. ЗАЩИТА ОТ РЕДАКТИРОВАНИЯ
    readonly_fields = ('created_at',)

    # 7. НАША НОВАЯ ФУНКЦИЯ ДЛЯ ОТОБРАЖЕНИЯ ВРЕМЕНИ
    def time_since_created(self, obj):
        # Вычисляем разницу между сейчас и временем создания
        time_diff = timezone.now() - obj.created_at
        
        # Если заявка свежая (меньше 1 часа), делаем текст жирным и желтым
        if time_diff.total_seconds() < 3600:
            color = "#d97706" # Темно-желтый/оранжевый цвет
            weight = "bold"
        else:
            color = "#666"    # Серый цвет для старых заявок
            weight = "normal"
            
        # timesince выдает строку типа "5 минут, 20 секунд", мы берем только первую часть
        time_str = timesince(obj.created_at, timezone.now()).split(',')[0]
        
        # format_html безопасно вставляет HTML-теги в админку
        return format_html(
            '<span style="color: {}; font-weight: {};">{} назад</span>',
            color,
            weight,
            time_str
        )
    
    # Настройки для колонки в админке
    time_since_created.short_description = "Создана"
    time_since_created.admin_order_field = 'created_at' # Чтобы можно было сортировать по клику