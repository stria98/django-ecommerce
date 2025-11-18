from rest_framework.test import APITestCase
from rest_framework import status
from catalog.models import Product

class PublicProductApiTest(APITestCase):
    def setUp(self):
        self.product = Product.objects.create(name="Oakley", price=120)

    def test_delete_product_is_public(self):
        response = self.client.delete(f"/api/products/{self.product.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_list_products_requires_auth(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
