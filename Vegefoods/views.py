from django.http import HttpResponse
from django.shortcuts import render


def homePage(request):
        return render(request,"index.html")

def abouts(request):
        return render(request,"about.html")

def Blog(request):
        return render(request,"blog.html")

def BlogSingle(request):
        return render(request,"blog-single.html")

def ContactUs(request):
        return render(request,"contact.html")

def Cart(request):
        return render(request,"cart.html")

def CheckOut(request):
        return render(request,"checkout.html")

def ShopingCart(request):
        return render(request,"shop.html")

def ProductSingle(request):
        return render(request,"product-single.html")

def WishList(request):
        return render(request,"wishlist.html")

def IndeX(request):
        return render(request,"index.html")