from django.contrib import admin
from .models.product import Product
from .models.category import Categary
from .models.customer import Customer
from .models.card import Card

class AdminProduct(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'description', 'category']
    
class AdminCustomer(admin.ModelAdmin):
    list_display = ['id', 'name', 'phone']
    
class AdminCard(admin.ModelAdmin):
    list_display = ['id', 'phone', 'product', 'image', 'price']

admin.site.register(Product, AdminProduct)
admin.site.register(Categary)
admin.site.register(Customer, AdminCustomer)
admin.site.register(Card, AdminCard)
