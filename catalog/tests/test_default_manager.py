from django.test import TestCase
from catalog.models import Product

class DefaultManagerTests(TestCase):
    def setUp(self):
        Product.objects.create(name="Sunglasses A", brand="Ray-Ban", price=159.99, image_url="", is_available=True)
        Product.objects.create(name="Sunglasses B", brand="Oakley", price=129.99, image_url="", is_available=False)

    def test_count_all_products(self):
        self.assertEqual(Product.objects.count(), 2)

    def test_filter_available(self):
        qs = Product.objects.filter(is_available=True)
        self.assertEqual(qs.count(), 1)
        self.assertEqual(qs.first().brand, "Ray-Ban")

    def test_filter_by_brand(self):
        qs = Product.objects.filter(brand="Oakley")
        self.assertEqual(qs.count(), 1)
        self.assertEqual(qs.first().name, "Sunglasses B")
