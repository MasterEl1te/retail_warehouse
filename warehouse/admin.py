from django.contrib import admin
from .models import Category, Warehouse, Product, Stock, Document, DocumentItem
from .services import post_document


class DocumentItemInline(admin.TabularInline):
    model = DocumentItem
    extra = 1


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('doc_type', 'number', 'date', 'warehouse', 'counterparty')
    list_filter = ('doc_type', 'warehouse')
    inlines = [DocumentItemInline]
    actions = ['post_docs']

    @admin.action(description='Провести выбранные документы')
    def post_docs(self, request, queryset):
        for doc in queryset:
            try:
                post_document(doc)
                self.message_user(request, f'{doc} проведён')
            except ValueError as e:
                self.message_user(request, str(e), level='error')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ('name', 'address')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('sku', 'name', 'category', 'unit', 'price', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('sku', 'name')


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ('product', 'warehouse', 'quantity', 'reserved')
    list_filter = ('warehouse',)
    search_fields = ('product__name', 'product__sku')

