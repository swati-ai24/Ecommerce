from django.urls import path
from . import views

urlpatterns = [
    path("products/", views.product_list, name="product_list"),
    path("category/<int:category_id>/", views.products_by_category, name="products_by_category"),
]
