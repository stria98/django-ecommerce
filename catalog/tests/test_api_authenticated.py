from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from catalog.models import Product

class AuthenticatedProductApiTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="stefano", password="12345")
        refresh = RefreshToken.for_user(self.user)
        self.token = str(refresh.access_token)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')

    def test_list_products_authenticated(self):
        Product.objects.create(name="Persol", price=180)
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_product(self):
        data = {
            "name": "Gucci",
            "price": 300,
            "brand": "Gucci",
            "image_url": "https://example.com/gucci.jpg"
        }
        response = self.client.post("/api/products/", data, format="json")
        print(response.data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        

