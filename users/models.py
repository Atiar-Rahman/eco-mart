from django.db import models
from django.contrib.auth.models import AbstractUser
from users.managers import UserManager
from core.models import BaseModel
# Create your models here.

class User(AbstractUser):
    username = None #remove the username field  
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30,null=True)
    last_name = models.CharField(max_length=30,null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    roles = models.ManyToManyField(
        "users.Role",
        related_name="users",
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    objects = UserManager()

    def __str__(self):
        return self.email

class VendorProfile(BaseModel):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="vendor_profile"
    )

    shop_name = models.CharField(
        max_length=100
    )

    shop_address = models.TextField(
        blank=True
    )
    logo = models.ImageField(upload_to='media/images/', null=True, blank=True)

    phone = models.CharField(
        max_length=20
    )

    verified = models.BooleanField(
        default=False
    )
    
class CustomerProfile(BaseModel):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="customer_profile"
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )
    
    
class Role(BaseModel):

    name = models.CharField(
        max_length=50,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    permissions = models.ManyToManyField(
        "Permission",
        related_name="roles",
        blank=True
    )

    def __str__(self):
        return self.name
    
class Permission(BaseModel):

    name = models.CharField(
        max_length=100
    )

    codename = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.codename