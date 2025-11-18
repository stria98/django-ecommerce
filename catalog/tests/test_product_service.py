from django.test import TestCase
from catalog.services import ProductService

class MockProductRepository:
    def __init__(self):
        self.created_products = []

    def create(self, **data):
        self.created_products.append(data)
        return data

    def get_all(self):
        return self.created_products

class ProductServiceTest(TestCase):
    def test_create_product_with_mock_repo(self):
        mock_repo = MockProductRepository()
        service = ProductService(mock_repo)

        product_data = {"name": "Occhiali da sole", "brand": "Ray-Ban", "price": 120}
        service.create_product(**product_data)

        self.assertEqual(len(mock_repo.created_products), 1)
        self.assertEqual(mock_repo.created_products[0]["name"], "Occhiali da sole")
