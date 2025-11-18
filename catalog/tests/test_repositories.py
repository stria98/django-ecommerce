from django.test import TestCase
from catalog.models import Product
from catalog.repositories import ProductRepository

class ProductRepositoryTest(TestCase):
    def setUp(self):
        self.repo = ProductRepository()
        Product.objects.create(name="Prada", price=200)

    def test_list_products_returns_queryset(self):
        products = self.repo.get_all()
        self.assertEqual(products.count(), 1)
        self.assertEqual(products.first().name, "Prada")

    def test_create_product_creates_new_product(self):
        product = self.repo.create(name="Versace", price=150)
        self.assertEqual(Product.objects.count(), 2)
        self.assertEqual(product.name, "Versace")
