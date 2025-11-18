from django.test import TestCase
from catalog.services import ProductService
from catalog.repositories import ProductRepository
from catalog.models import Product

class ProductServiceTest(TestCase):
    def setUp(self):
        self.repo = ProductRepository()
        self.service = ProductService(self.repo)

    def test_create_product(self):
        product = self.service.create_product(name="Gucci", price=250)
        self.assertEqual(product.name, "Gucci")
        self.assertEqual(Product.objects.count(), 1)

    def test_list_products(self):
        Product.objects.create(name="RayBan", price=99)
        products = self.service.list_products()
        self.assertEqual(len(products), 1)
