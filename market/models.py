from django.db import models
from accounts.models import CustomUser


class Category(models.Model):
    title = models.CharField(
        verbose_name='カテゴリ',
        max_length=20)
    
    def __str__(self):
        return self.title

class Item(models.Model):
    seller = models.ForeignKey(
        CustomUser,
        verbose_name='出品者',
        on_delete=models.CASCADE
        )
    category = models.ForeignKey(
        Category,
        verbose_name='カテゴリ',
        on_delete=models.PROTECT
        )
    
    name = models.CharField(
        verbose_name='商品名', 
        max_length=200       
        )
    
    price = models.IntegerField(
        verbose_name='価格'
    )

    stock = models.IntegerField(
        verbose_name='在庫数',
        default=1
    )

    description = models.TextField(
        verbose_name='商品説明',
        )
    
    image1 = models.ImageField(
        verbose_name='メイン画像',
        upload_to = 'item_images'
        )
    
    image2 = models.ImageField(
        verbose_name='サブ画像',
        upload_to = 'item_images',
        blank=True,           
        null=True              
        )

    posted_at = models.DateTimeField(
        verbose_name='出品日時',
        auto_now_add=True       
        )
    
    class Meta:
        verbose_name_plural = 'Item'

    def __str__(self):
        return self.name
