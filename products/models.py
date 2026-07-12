from django.db import models
from core.models import BaseModel

# Create your models here.

class Category(BaseModel):
    title = models.CharField(max_length=100, db_index=True)
    description = models.TextField(null=True, blank=True)
    slug = models.SlugField(unique=True)
    image = models.ImageField(upload_to='media/category/', null=True, blank=True)
    
    
    
    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class Brand(BaseModel):
    name = models.CharField(max_length=100, db_index=True)
    logo = models.ImageField(upload_to='media/logo/')
    
    
    class Meta:
        ordering = ['-created_at']

    
class Tag(BaseModel):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    slug = models.SlugField(
        unique=True
    )


    def __str__(self):
        return self.name




class Product(BaseModel):

    class StatusChoices(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"
        ARCHIVED = "archived", "Archived"

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name = models.CharField(max_length=200)

    slug = models.SlugField(
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    thumbnail = models.ImageField(
        upload_to="products/",
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.DRAFT
    )
    tags = models.ManyToManyField(
        Tag,
        related_name="products",
        blank=True
    )

    def __str__(self):
        return self.name
    
    
    

    def __str__(self):
        return self.name
    
class ProductImage(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(
        upload_to="products/images/",
    )

    alt_text = models.CharField(
        max_length=255,
        blank=True
    )

    is_primary = models.BooleanField(
        default=False
    )

    sort_order = models.PositiveIntegerField(
        default=0
    )


    class Meta:
        ordering = ["sort_order", "-created_at"]


    def __str__(self):
        return f"{self.product.name} image"


class ProductVariant(BaseModel):
    class StatusChoices(models.TextChoices):
        ACTIVE = "active", "Active"
        INACTIVE = "inactive", "Inactive"
        OUT_OF_STOCK = "out_of_stock", "Out of Stock"
        DISCONTINUED = "discontinued", "Discontinued"
        
        
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="variants"
    )


    sku = models.CharField(
        max_length=100,
        unique=True,
        db_index=True
    )


    name = models.CharField(
        max_length=150,
        help_text="Example: Red / XL"
    )


    color = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )


    size = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )


    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )


    stock = models.PositiveIntegerField(
        default=0
    )


    image = models.ImageField(
        upload_to="product_variants/",
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.ACTIVE,
        db_index=True
    )

    def __str__(self):
        return f"{self.product.name} - {self.name}"


class ProductVariantImage(BaseModel):

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(
        upload_to="variants/images/"
    )

    is_primary = models.BooleanField(
        default=False
    )
    
    def __str__(self):
        return f'{self.variant.name}'
    

class ProductVideo(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='videos')
    video = models.FileField(upload_to='media/video/')
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)

class Attribute(BaseModel):
    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


class AttributeValue(BaseModel):
    attribute = models.ForeignKey(
        Attribute,
        on_delete=models.CASCADE,
        related_name="values"
    )

    value = models.CharField(
        max_length=100
    )

    def __str__(self):
        return f"{self.attribute.name}: {self.value}"


class VariantAttribute(BaseModel):

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.CASCADE,
        related_name="attributes"
    )

    attribute_value = models.ForeignKey(
        AttributeValue,
        on_delete=models.CASCADE
    )