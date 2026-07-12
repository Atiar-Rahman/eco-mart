from django.db import models
from django.contrib.auth import get_user_model
from core.models import BaseModel
from products.models import Product
User = get_user_model()

# Create your models here.
class Wishlist(BaseModel):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='wishs'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='wishs'
    )
    
    