from django.test import TestCase
from catalog.models import Product

class ProductModelTest(TestCase):
    def test_product_creation(self):
        product = Product.objects.create(name="Occhiali RayBan", price=99)
        self.assertEqual(product.name, "Occhiali RayBan")
        self.assertEqual(product.price, 99)
        self.assertIsNotNone(product.id)
