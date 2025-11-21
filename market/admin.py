from django.contrib import admin
from .models import Category, Item

class CategoryAdmin(admin.ModelAdmin):
  list_display = ('id', 'title')
  list_display_links = ('id', 'title')

class ItemAdmin(admin.ModelAdmin):
  list_display = ('id', 'name', 'price', 'seller', 'posted_at')
  list_display_links = ('id', 'name')
# Django管理サイトにCategoryを登録
admin.site.register(Category, CategoryAdmin)

# Django管理サイトにItem、ItemAdminを登録
admin.site.register(Item, ItemAdmin)
