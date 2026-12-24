from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Warehouse(models.Model):
    name = models.CharField(max_length=100, unique=True)
    address = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name = 'Склад'
        verbose_name_plural = 'Склады'

    def __str__(self):
        return self.name


class Product(models.Model):
    sku = models.CharField(max_length=50, unique=True, verbose_name='Артикул')
    name = models.CharField(max_length=200, verbose_name='Наименование')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products', verbose_name='Категория')
    unit = models.CharField(max_length=20, default='шт', verbose_name='Ед. изм.')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    is_active = models.BooleanField(default=True, verbose_name='Активен')

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

    def __str__(self):
        return f'{self.sku} — {self.name}'


class Stock(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='stocks', verbose_name='Товар')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='stocks', verbose_name='Склад')
    quantity = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name='Остаток')
    reserved = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name='Резерв')

    class Meta:
        unique_together = ('product', 'warehouse')
        verbose_name = 'Остаток'
        verbose_name_plural = 'Остатки'

    def __str__(self):
        return f'{self.product} @ {self.warehouse}: {self.quantity}'


class Document(models.Model):
    TYPE_CHOICES = [
        ('income', 'Приход'),
        ('expense', 'Расход'),
    ]
    doc_type = models.CharField(max_length=10, choices=TYPE_CHOICES, verbose_name='Тип')
    number = models.CharField(max_length=50, verbose_name='Номер')
    date = models.DateField(verbose_name='Дата')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, verbose_name='Склад')
    counterparty = models.CharField(max_length=200, blank=True, verbose_name='Контрагент')
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, null=True, blank=True, verbose_name='Создал')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Документ'
        verbose_name_plural = 'Документы'

    def __str__(self):
        return f'{self.get_doc_type_display()} №{self.number}'


class DocumentItem(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='items', verbose_name='Документ')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='Товар')
    quantity = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Количество')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Цена')

    class Meta:
        verbose_name = 'Строка документа'
        verbose_name_plural = 'Строки документа'

    def __str__(self):
        return f'{self.product} x {self.quantity}'