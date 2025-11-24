from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Customer(models.Model):
    customer_user = models.OneToOneField(User,on_delete=models.CASCADE,null=False)

class Restaurent(models.Model):
    restauernt_user = models.ForeignKey(User,on_delete=models.CASCADE,null=False)
    restaurent_name = models.CharField(max_length=200)
    cuisine_type = models.CharField(max_length=200)
    address = models.TextField()
    email = models.EmailField()
    phone = models.BigIntegerField()
    hours_monday = models.CharField(max_length=200)
    hours_tuesday = models.CharField(max_length=200)
    hours_wednesday = models.CharField(max_length=200)
    hours_thursday = models.CharField(max_length=200)
    hours_friday = models.CharField(max_length=200)
    hours_saturday = models.CharField(max_length=200)
    hours_sunday = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='restaurant_logos/')

class MenuItem(models.Model):

    CATEGORY_CHOICES = [
        ('appetizer', 'Appetizers'),
        ('main', 'Main Course'),
        ('dessert', 'Desserts'),
        ('beverage', 'Beverages'),
        ('side', 'Side Dishes'),
    ]
    restaurent = models.ForeignKey(Restaurent, on_delete=models.CASCADE,null=False,default=None)

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.IntegerField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    # Special tags (checkboxes)
    is_popular = models.BooleanField(default=False)
    is_special = models.BooleanField(default=False)

    # Image
    image = models.ImageField(upload_to='menu_items/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

