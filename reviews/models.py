from django.db import models
from core.models import BaseModel
from products.models import Product
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.
class ProductReview(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    rating = models.PositiveSmallIntegerField()

    comment = models.TextField()