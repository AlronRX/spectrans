from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # 1. Какие колонки показываем в таблице
    list_display = ('id', 'name', 'phone', 'service', 'status', 'created_at')
    
    # 2. Фильтры справа
    list_filter = ('status', 'created_at')
    
    # 3. Поиск
    search_fields = ('name', 'phone', 'email')
    
    # 4. РАЗРЕШАЕМ МЕНЯТЬ СТАТУС ПРЯМО В ТАБЛИЦЕ (без захода в заявку)
    list_editable = ('status',)
    
    # 5. Оставляем ссылку на карточку заявки по клику на ID
    list_display_links = ('id', 'name')
    
    # 6. ДОБАВЛЯЕМ КНОПКИ БЫСТРЫХ ДЕЙСТВИЙ (сверху, где выпадающий список)
    actions = ['mark_processed', 'mark_done', 'mark_cancelled']

    # Функции для этих кнопок
    @admin.action(description="Сменить статус на 'В обработке'")
    def mark_processed(self, request, queryset):
        queryset.update(status='processed')

    @admin.action(description="Сменить статус на 'Выполнена'")
    def mark_done(self, request, queryset):
        queryset.update(status='done')

    @admin.action(description="Сменить статус на 'Отменена'")
    def mark_cancelled(self, request, queryset):
        queryset.update(status='cancelled')