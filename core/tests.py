from datetime import timedelta

from django.contrib.staticfiles import finders
from django.core import mail
from django.test import TestCase
from django.utils import timezone

from equipment.models import Equipment
from orders.models import Order
from services.models import Service


class WebsiteTests(TestCase):
    def test_public_pages(self):
        for path in ("/", "/equipment/", "/services/", "/about/", "/contacts/",
                     "/portfolio/", "/portfolio/vis/", "/order/"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)
        self.assertContains(self.client.get("/about/"), "Объединение строителей Приамурья")

    def test_catalog(self):
        response = self.client.get("/equipment/")
        self.assertContains(response, "15–17 т")
        self.assertContains(response, "Экскаватор с гидромолотом")
        for item in Equipment.objects.filter(is_active=True):
            self.assertTrue(finders.find(item.static_image), item.name)

    def test_order_from_catalog(self):
        machine = Equipment.objects.get(name="Экскаватор с гидромолотом")
        form = self.client.get("/order/", {"equipment": machine.pk}).context["form"]
        self.assertEqual(form.initial["purpose"], machine.name)
        data = dict(name="Иван", email="test@example.org", phone="+79140000000",
                    consent="on", purpose=form.initial["purpose"], service=Service.objects.first().pk)
        today = timezone.localdate()
        self.client.post("/order/", dict(data, duration=today - timedelta(days=1)))
        self.assertFalse(Order.objects.exists())
        response = self.client.post("/order/", dict(data, duration=today))
        self.assertRedirects(response, "/order/")
        self.assertEqual(Order.objects.get().purpose, machine.name)
        self.assertIn(machine.name, mail.outbox[0].body)
        self.assertIn(today.isoformat(), mail.outbox[0].body)

    def test_private_notifications(self):
        self.assertIn(self.client.get("/admin-check-new-orders/").status_code, (302, 403))
