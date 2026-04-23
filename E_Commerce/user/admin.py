from django.contrib import admin
from .models import User, UserProfile, Product, Category, Order, OrderItem, Cart

# Register your models here.
admin.site.register(User)
admin.site.register(UserProfile)
admin.site.register(Product)
admin.site.register(Category)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Cart)

