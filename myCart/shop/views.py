from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Product, Contact, Orders,OrderUpdate
from math import ceil
from django.contrib import messages 
import json
from django.http import JsonResponse

# Create your views here.
def index(request):
    # products = Product.objects.all()
    # print(products)
    # n = len(products)
    # nSlides = n//4 + ceil((n/4)-(n//4))

    allProds = []
    catprods = Product.objects.values('category', 'id')
    cats = {item['category'] for item in catprods}
    for cat in cats:
        prod = Product.objects.filter(category=cat)
        n = len(prod)
        nSlides = n // 4 + ceil((n / 4) - (n // 4))
        allProds.append([prod, range(1, nSlides), nSlides])
 
    # params = {'no_of_slides':nSlides, 'range': range(1,nSlides),'product': products}
    # allProds = [[products, range(1, nSlides), nSlides],
    #             [products, range(1, nSlides), nSlides]]
    params = {'allProds':allProds}
    return render(request, 'shop/index.html', params)

def about(request):
    return render(request, 'shop/about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if name and email and message:
            contact = Contact(name=name, email=email, subject=subject, message=message)
            contact.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect('ContactUs')  # redirect back to contact page
        else:
            messages.error(request, "Please fill all required fields.")

    return render(request, 'shop/contact.html')


def productView(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'shop/productView.html', {'product': product})
  

def tracker(request):
    if request.method == "POST":
        orderId = request.POST.get('orderId', '')
        email = request.POST.get('email', '')
        try:
            order = Orders.objects.filter(order_id=orderId, email=email)
            if order.exists():
                updates = OrderUpdate.objects.filter(order_id=orderId)
                response_data = [
                    {'text': u.update_desc, 'time': u.timestamp.strftime('%Y-%m-%d')}
                    for u in updates
                ]
                return JsonResponse(response_data, safe=False)
            else:
                return JsonResponse([], safe=False)
        except Exception as e:
            return JsonResponse([], safe=False)

    return render(request, 'shop/tracker.html')


   

def checkout(request):
    if request.method == "POST":
        name =request.POST.get('name')
        email =request.POST.get('email')
        address =request.POST.get('address')
        phone =request.POST.get('phone')
        zip_code =request.POST.get('zip_code')
        state =request.POST.get('state')
        city =request.POST.get('city')
        
        if name and email and address and phone and zip_code and state and city:
            order=Orders.objects.create(name=name, email=email, address=address, phone=phone, zip_code=zip_code, state=state, city=city)
            order.save()
            update = OrderUpdate(order_id=order.order_id, update_desc="The order has been placed")
            update.save()
            messages.success(request, "Your order has been placed successfully!")
            return redirect('Checkout')  # redirect back to checkout page
        else:
            messages.error(request, "Please fill all required fields.")
    return render(request, 'shop/checkout.html')       

def search(request):
    return render(request, 'shop/search.html')    


