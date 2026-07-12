from django.db import models
from django.contrib.auth.models import AbstractUser
from users.managers import UserManager

# Create your models here.

class User(AbstractUser):
    
    class choices(models.TextChoices):
        CUSTOMER = 'customer', 'Customer'
        SELLER = 'seller', 'Seller'
        ADMIN = 'admin', 'Admin'
        
    username = None #remove the username field  
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30,null=True)
    last_name = models.CharField(max_length=30,null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    
    role = models.CharField(max_length=20, choices=choices.choices, default=choices.CUSTOMER)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    objects = UserManager()

    def __str__(self):
        return self.email
    
    
    
