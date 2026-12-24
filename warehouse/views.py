from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import user_passes_test

from .models import Product, Stock, Document
from .services import post_document


def product_list(request):
    products = Product.objects.select_related('category').all().order_by('name')
    return render(request, 'warehouse/product_list.html', {'products': products})


def stock_list(request):
    stocks = (
        Stock.objects
        .select_related('product', 'warehouse')
        .all()
        .order_by('warehouse__name', 'product__name')
    )
    return render(request, 'warehouse/stock_list.html', {'stocks': stocks})


@login_required
def document_list(request):
    docs = (
        Document.objects
        .select_related('warehouse')
        .all()
        .order_by('-date', '-id')
    )
    return render(request, 'warehouse/document_list.html', {'docs': docs})


@login_required
def document_post(request, pk):
    doc = Document.objects.get(pk=pk)
    try:
        post_document(doc)
        messages.success(request, f'{doc} проведён')
    except ValueError as e:
        messages.error(request, str(e))
    return redirect('warehouse:document_list')