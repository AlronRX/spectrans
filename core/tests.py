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

    def test_privacy_policy(self):
        for path in ("/", "/equipment/", "/order/"):
            self.assertContains(self.client.get(path), 'href="/privacy/"', count=2 if path == "/order/" else 1)
        policy = self.client.get("/privacy/")
        self.assertContains(policy, "https://spectrans14.ru")
        self.assertContains(policy, "8. Заключительные положения")
        self.assertNotContains(policy, "____")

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


    def test_category_filters_and_inactive_machines(self):
        machine = Equipment.objects.get(name="Дорожный каток")
        response = self.client.get("/equipment/", {"type": "Катки"})
        self.assertEqual(list(response.context["fleet"]), [machine])
        machine.is_active = False
        machine.save(update_fields=["is_active"])
        self.assertNotContains(self.client.get("/equipment/"), machine.name)
        self.assertIsNone(self.client.get("/order/", {"equipment": machine.pk}).context["machine"])

    def test_active_service_preselection(self):
        service = Service.objects.get(slug="earthworks")
        url = "/order/?service=earthworks"
        self.assertEqual(self.client.get(url).context["form"].initial["service"], service)
        service.is_active = False
        service.save(update_fields=["is_active"])
        self.assertIsNone(self.client.get(url).context["form"].initial["service"])

    def test_repeat_order_does_not_send_twice(self):
        machine = Equipment.objects.get(name="Дорожный каток")
        url = f"/order/?equipment={machine.pk}"
        token = self.client.get(url).context["form"]["submission"].value()
        self.assertTrue(token)
        data = dict(name="Иван", email="test@example.org", phone="+7 (914) 000-00-00",
                    consent="on", purpose="На площадку", submission=token)
        for _ in range(2):
            self.assertRedirects(self.client.post(url, data), "/order/")
        self.assertIn(machine.name, Order.objects.get().purpose)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("На площадку", mail.outbox[0].body)

    def test_invalid_contact_details(self):
        data = dict(name="Иван", email="test@example.org", phone="+7 (914) 000-00-0")
        response = self.client.post("/order/", data)
        self.assertIn("phone", response.context["form"].errors)
        self.assertIn("consent", response.context["form"].errors)
        self.assertFalse(Order.objects.exists())
        self.assertFalse(mail.outbox)

    def test_custom_404(self):
        response = self.client.get("/missing/")
        self.assertContains(response, "Страница не найдена", status_code=404)
