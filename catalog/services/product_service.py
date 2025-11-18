class ProductService:
    """Servizio che incapsula la logica di business dei prodotti."""
    
    def __init__(self, repository):
        self.repository = repository  # DI manuale

    def list_products(self):
        return self.repository.get_all()

    def create_product(self, **data):
        return self.repository.create(**data)

    def remove_product(self, product_id):
        return self.repository.delete(product_id)
