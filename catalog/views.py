from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer
from catalog.repositories import ProductRepository
from catalog.services import ProductService
from rest_framework.permissions import IsAuthenticated, AllowAny
from dj_rest_auth.registration.views import SocialLoginView
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from rest_framework.decorators import action
from rest_framework.response import Response
from catalog.serializers import ProductDetailSerializer
from catalog.services.product_aggregator import ProductAggregatorService

class ProductViewSet(viewsets.ModelViewSet):
    #queryset = Product.objects.all()
    #serializer_class = ProductSerializer
    #permission_classes = [AllowAny()]
    serializer_class = ProductSerializer
    queryset = Product.objects.none()

    def get_queryset(self):
        repo = ProductRepository()
        service = ProductService(repo)
        return service.list_products()

    def perform_create(self, serializer):
        repo = ProductRepository()
        service = ProductService(repo)
        service.create_product(**serializer.validated_data)

    def get_permissions(self):
        if self.action == 'destroy':  # DELETE pubblico
            return [AllowAny()]  # senza parentesi
        return [IsAuthenticated()]
    
    @action(detail=True, methods=['get'], url_path='details', permission_classes=[AllowAny])
    def product_details(self, request, pk=None):
        """Restituisce dati arricchiti (DB + fonte esterna)."""
        service = ProductAggregatorService()
        data = service.get_product_data(pk)
        serializer = ProductDetailSerializer(data)
        return Response(serializer.data)


class GoogleLogin(SocialLoginView):
    adapter_class = GoogleOAuth2Adapter
