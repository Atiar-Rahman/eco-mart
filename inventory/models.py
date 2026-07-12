from django.db import models
from core.models import BaseModel
from products.models import ProductVariant


# Create your models here.
class Inventory(BaseModel):
    variant = models.OneToOneField(
        ProductVariant,
        on_delete=models.CASCADE,
        related_name="inventory"
    )

    quantity = models.PositiveIntegerField(default=0)

    low_stock_threshold = models.PositiveIntegerField(default=5)


class InventoryHistory(BaseModel):

    class Action(models.TextChoices):
        PURCHASE = "purchase", "Purchase"
        SALE = "sale", "Sale"
        RETURN = "return", "Return"
        RESTOCK = "restock", "Restock"
        DAMAGE = "damage", "Damage"
        ADJUSTMENT = "adjustment", "Adjustment"

    inventory = models.ForeignKey(
        Inventory,
        on_delete=models.CASCADE,
        related_name="history"
    )

    action = models.CharField(
        max_length=20,
        choices=Action.choices
    )

    quantity = models.IntegerField()

    note = models.TextField(blank=True)