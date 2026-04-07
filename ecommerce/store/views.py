from django.shortcuts import render , redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Product
from django.contrib.auth.models import User
from .models import Product, Order, OrderItem

def loginUser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request , username=username , password=password)

        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            messages.error(request,"invalid username or password")
    
    return render(request, 'store/login.html')

def logoutUser(request):
    logout(request)
    return redirect('login')

def home(request):
    products = Product.objects.all()
    return render(request , 'store/home.html' , {'products' : products})

def addToCart(request,product_id):
     products = Product.objects.all()
     product = Product.objects.get(id=product_id)
     customer = request.user

     order, created = Order.objects.get_or_create(customer=customer , complete=False)
     orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)
     orderItem.quantity+=1
     orderItem.save()

     return redirect('home')

def registerUser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.create_user(username=username, password=password)
        user.save()

        return redirect('login')

    return render(request, 'store/register.html')

def cart(request):
    user = request.user

    order, created = Order.objects.get_or_create(customer=user, complete=False)
    items = order.orderitem_set.all()

    return render(request, 'store/cart.html', {'items': items, 'order': order})

def updateItem(request, product_id, action):
    product = Product.objects.get(id=product_id)
    user = request.user

    order, created = Order.objects.get_or_create(customer=user, complete=False)
    orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)

    if action == 'add':
        orderItem.quantity += 1
    elif action == 'remove':
        orderItem.quantity -= 1

    if orderItem.quantity <= 0:
        orderItem.delete()
    else:
        orderItem.save()

    return redirect('cart')


    
    
            