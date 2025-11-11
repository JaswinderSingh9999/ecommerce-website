from django.db import models
from .product import Product


class Card(models.Model):
    phone = models.IntegerField()
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    image =  models.ImageField(null=True,blank=True)
    quantity = models.PositiveBigIntegerField(default=1)
    price = models.IntegerField(default=0)
    