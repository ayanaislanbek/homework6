from django.db import models
from common.models import BaseModel
from user.models import CustomUser

class Category(BaseModel):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Category'
  


class Product(BaseModel):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=7, decimal_places=2, default=0.00)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    


    def __str__(self):
        return f'{self.title}: {self.category}'

    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Product'





STARS = (
    (i , '*' *i) for i in range (1,6)
)

class Review(models.Model):
    text = models.TextField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE,  related_name='reviews')
    stars = models.IntegerField(choices=STARS, default=1)

    def __str__(self):
        return f'{self.stars}...{self.text}...{self.product}'
    
    class Meta:
        verbose_name = 'Review'
        verbose_name_plural = 'Review'

