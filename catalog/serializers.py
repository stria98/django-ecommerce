from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

# 👉 Serializer aggiuntivo per dati eterogenei
class ReviewSerializer(serializers.Serializer):
    user = serializers.CharField()
    comment = serializers.CharField()

class ProductDetailSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    brand = serializers.CharField()
    price = serializers.FloatField()
    image_url = serializers.URLField(allow_null=True)
    is_available = serializers.BooleanField(default=True)
    rating = serializers.FloatField()
    reviews = ReviewSerializer(many=True)