# catalog/services/product_aggregator.py
from catalog.models import Product

class ProductAggregatorService:
    """Service per combinare dati interni ed esterni di un prodotto."""

    def get_product_data(self, product_id):
        product = Product.objects.get(pk=product_id)

        # simuliamo dati da API esterna
        external_data = self.fetch_external_data(product)

        # uniamo i dati in un unico dict
        return {
            "id": product.id,
            "name": product.name,
            "brand": product.brand,
            "price": float(product.price),
            "image_url": product.image_url,
            "is_available": product.is_available,
            "rating": external_data["rating"],
            "reviews": external_data["reviews"]
        }

    def fetch_external_data(self, product):
        """Simula chiamata API esterna (es. Inventory o Review Service)."""
        return {
            "rating": 4.7,
            "reviews": [
                {"user": "Mario", "comment": "Occhiali top!"},
                {"user": "Luca", "comment": "Spedizione veloce"}
            ]
        }
