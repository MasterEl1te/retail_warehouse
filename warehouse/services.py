from django.db import transaction
from .models import Document, Stock


@transaction.atomic
def post_document(doc: Document):
    """Проводит документ: пересчитывает остатки по складу."""
    for item in doc.items.all():
        stock, _ = Stock.objects.select_for_update().get_or_create(
            product=item.product,
            warehouse=doc.warehouse,
        )
        if doc.doc_type == 'income':
            stock.quantity += item.quantity
        else:
            if stock.quantity < item.quantity:
                raise ValueError(
                    f'Недостаточно товара «{item.product}» на складе «{doc.warehouse}»'
                )
            stock.quantity -= item.quantity
        stock.save()