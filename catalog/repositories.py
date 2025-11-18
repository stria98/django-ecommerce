from catalog.models import Product

class ProductRepository:
    """Repository per l'accesso ai prodotti."""
    
    def get_all(self):
        return Product.objects.all()

    def get_by_id(self, product_id):
        return Product.objects.get(pk=product_id)

    def create(self, **data):
        return Product.objects.create(**data)

    def delete(self, product_id):
        return Product.objects.filter(pk=product_id).delete()