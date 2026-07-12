from django.db import models
from core.models import BaseModel
from products.models import Product

# Create your models here.
class ProductFAQ(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="faqs"
    )

    question = models.CharField(
        max_length=255
    )

    answer = models.TextField()
    
    