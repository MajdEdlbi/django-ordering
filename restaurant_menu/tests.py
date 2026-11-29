from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Item


class MenuViewsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user("chef", password="pass12345")
        cls.available = Item.objects.create(
            meal="Hummus", description="Chickpeas and tahini", price=Decimal("12.50"),
            meal_type="starters", author=cls.user, status=True,
        )
        cls.unavailable = Item.objects.create(
            meal="Kunafa", description="Sweet cheese pastry", price=Decimal("18.00"),
            meal_type="desserts", author=cls.user, status=False,
        )

    def test_menu_lists_only_available_items(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hummus")
        self.assertNotContains(response, "Kunafa")

    def test_detail_page_shows_item(self):
        response = self.client.get(reverse("menu_item", args=[self.available.pk]))
        self.assertContains(response, "Chickpeas and tahini")
        self.assertContains(response, "12.50")

    def test_unavailable_item_detail_returns_404(self):
        response = self.client.get(reverse("menu_item", args=[self.unavailable.pk]))
        self.assertEqual(response.status_code, 404)
