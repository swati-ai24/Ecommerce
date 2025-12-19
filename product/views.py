from django.shortcuts import render, get_object_or_404
from .models import Category, Product


# Show all products + all categories (for filtering / sidebar / navbar)
def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, "vegefoods/product_list.html", {
        "products": products,
        "categories": categories
    })


# Show products filtered by category
def products_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()  # to keep sidebar visible
    return render(request, "vegefoods/products_by_category.html", {
        "category": category,
        "products": products,
        "categories": categories
    })
