from django.db import models

class AvailableProductManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_available=True)

class Product(models.Model):
    name = models.CharField(max_length=255)
    brand = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField()
    is_available = models.BooleanField(default=True)

    # Manager di default
    objects = models.Manager()

    # Manager personalizzato
    available = AvailableProductManager()

    def __str__(self):
        return self.name
