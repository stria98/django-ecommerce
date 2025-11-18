from django.test import TestCase
from catalog.models import Product

class CustomManagerTests(TestCase):
    def setUp(self):
        Product.objects.create(name="Aviator", brand="Ray-Ban", price=150, image_url="", is_available=True)
        Product.objects.create(name="Holbrook", brand="Oakley", price=130, image_url="", is_available=False)

    def test_available_manager_returns_only_available_products(self):
        available_products = Product.available.all()
        self.assertEqual(available_products.count(), 1)
        self.assertEqual(available_products.first().name, "Aviator")
