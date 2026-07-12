from django.db import models
from core.models import BaseModel


# Create your models here.
class Coupon(BaseModel):

    code = models.CharField(
        max_length=50,
        unique=True
    )

    discount_percent = models.PositiveIntegerField()

    active = models.BooleanField(default=True)

    expiry_date = models.DateTimeField()