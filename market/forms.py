from django.forms import ModelForm
from .models import Item
from django import forms


class ItemForm(ModelForm):

    class Meta:
        model = Item
        fields = ['category', 'name', 'price', 'stock', 'description', 'image1', 'image2']


