from django.shortcuts import render,redirect
from ecommerce.models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.models import Group
from django.contrib.auth import login,logout,authenticate
from .decorator import *
from django.contrib.auth.decorators import login_required
# Create your views here.
def registration(request):
    if request.method == "POST":
        print("POST DATA:", request.POST)

        data = request.POST
        username = data.get("username")
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        email = data.get("email")
        password = data.get("password")
        print(username,first_name,last_name,email,password)
        if User.objects.filter(username=username).exists():
            messages.error(request,"the username is already taken")
            return redirect("registration")
        
            
        customer_user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password
            )
        
        Customer.objects.create(customer_user=customer_user)

        group = Group.objects.get(name="customer")
        customer_user.groups.add(group)
        login(request,customer_user)
        return redirect("home")
    return render(request,"registration.html")
@unauthenticacted_user
def sign(request):
    if request.method == "POST":
        data = request.POST
        username = data.get("username")
        password = data.get("password")

        user = authenticate(request,username = username ,password=password)
        if user is not None:
            login(request,user)
            if request.user.groups.filter(name= "admin").exists():
                return redirect("admin_page")
            return redirect("home")
        else:
            messages.error(request,"invalid username or password")
            return redirect("sign")
    return render(request,"signin.html")


@login_required(login_url='sign')
@restriction(allowed_roles=["customer"])
def home(request):
    return render(request,"index.html")


@login_required(login_url='sign')
def about_us(request):
    return render(request,"about-us.html")


@login_required(login_url='sign')
@restriction(allowed_roles=["admin"])
def admin_add_restaurent(request):
    if request.method == "POST":

        # Get POST data
        restaurant_name = request.POST.get("restaurant-name")
        cuisine_type_list = request.POST.getlist("cuisine_type")   # MULTI-SELECT
        cuisine_type = ",".join(cuisine_type_list)                 # Convert list to string

        address = request.POST.get("address")
        phone = request.POST.get("phone")

        hours_monday = request.POST.get("hours_monday")
        hours_tuesday = request.POST.get("hours_tuesday")
        hours_wednesday = request.POST.get("hours_wednesday")
        hours_thursday = request.POST.get("hours_thursday")
        hours_friday = request.POST.get("hours_friday")
        hours_saturday = request.POST.get("hours_saturday")
        hours_sunday = request.POST.get("hours_sunday")

        logo = request.FILES.get("logo")  # FILE UPLOAD

        username =request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")

        if User.objects.filter(username=username).exists():
            messages.error(request,"the username is already taken")
            return redirect("add_restaurent")
        
        restaurent_user = User.objects.create_user(
                username=username,  
                email=email,    
                password=password
            )
        

        # Check if user already has a restaurant

        # Save to DB
        restaurant = Restaurent.objects.create(
            restauernt_user=restaurent_user,
            restaurent_name=restaurant_name,
            cuisine_type=cuisine_type,
            address=address,
            email=email,
            phone=phone,
            hours_monday=hours_monday,
            hours_tuesday=hours_tuesday,
            hours_wednesday=hours_wednesday,
            hours_thursday=hours_thursday,
            hours_friday=hours_friday,
            hours_saturday=hours_saturday,
            hours_sunday=hours_sunday,
            logo=logo
        )

        group = Group.objects.get(name="restaurent")
        restaurent_user.groups.add(group)
        messages.success(request, "Restaurant added successfully!")
        return redirect("admin_page")



    return render(request,"add-res.html")


def error_page(request):
    return render(request,"404 page.html")


def logout_function(request):
    logout(request)
    return redirect("sign")


@restriction(allowed_roles=["admin"])
def admin_page(request):
    total_customer = User.objects.filter(groups__name="customer").count() 
    total_restaurent = Restaurent.objects.all().count()
    context ={
        "total_customer":total_customer,
        "total_restaurent":total_restaurent
    }  
    return render(request,"admin_homepage.html",context)

def restaurents(request):
    restaurent = Restaurent.objects.all()
    context={
        "restaurents":restaurent
    }
    return render(request,"restaurents.html",context)


@restriction(allowed_roles=["restaurent"])
def add_menu(request):
    restaurent = request.user.restaurent_set.first()
    

    

    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        price = request.POST.get("price")
        category = request.POST.get("category")
        is_popular = request.POST.get("is_popular") == 'on'
        is_special = request.POST.get("is_special") == 'on'
        image = request.FILES.get("image")

        MenuItem.objects.create(
            restaurent=restaurent,
            name=name,
            description=description,
            price=price,
            category=category,
            is_popular=is_popular,
            is_special=is_special,
            image=image
        )

        messages.success(request, "Menu item added successfully!")
        return redirect("add_menu")
    menu_items = MenuItem.objects.filter(restaurent=restaurent)
    context={
        "menuitems":menu_items
    }
    
    return render(request,"add-menu.html",context)