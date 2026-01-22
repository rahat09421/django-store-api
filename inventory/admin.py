from django.contrib import admin
from .models import Store, Product
# Register your models here.
@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'is_active')
    
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock_count', 'store')
    list_filter = ('store',)