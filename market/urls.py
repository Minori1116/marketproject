from django.urls import path
from . import views

app_name = 'market'

urlpatterns = [
    path('', views.ItemIndexView.as_view(), name='index'),
    path('item/create/', views.ItemCreateView.as_view(), name='item_create'),
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),
    path('items/category/<int:category>/',views.ItemCategoryView.as_view(),name='items_cat'),
    path('items/seller/<int:user>/',views.ItemUserView.as_view(),name='seller_list'),
    path('item/<int:pk>/',views.ItemDetailView.as_view(),name='item_detail'),
    path('mypage/',views.MyItemPageView.as_view(),name='mypage'),
    path('item/<int:pk>/delete/',views.ItemDeleteView.as_view(),name='item_delete'),
    path('item/<int:pk>/update/',views.ItemUpdateView.as_view(),name='item_update'),
    path('item/<int:pk>/purchase/', views.ItemPurchaseView.as_view(), name='item_purchase'),
    path('purchase_done/', views.PurchaseSuccessView.as_view(), name='purchase_done'),
]