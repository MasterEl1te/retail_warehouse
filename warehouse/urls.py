from django.urls import path
from . import views

app_name = 'warehouse'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('stocks/', views.stock_list, name='stock_list'),
    path('documents/', views.document_list, name='document_list'),
    path('documents/<int:pk>/post/', views.document_post, name='document_post'),
]