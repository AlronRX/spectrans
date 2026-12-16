from django.contrib import admin
from django.urls import path, include
from orders import views as order_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path('order/', order_views.order_form_view, name='order_form'),
    path("equipment/", include("equipment.urls")),
    path("portfolio/", include("portfolio.urls")),
    
    # ВОТ ЭТА СТРОЧКА ДОЛЖНА БЫТЬ ЗДЕСЬ
    path('admin-check-new-orders/', admin.site.admin_view(order_views.check_new_orders), name='check_new_orders'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
