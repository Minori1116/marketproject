from django.shortcuts import render, redirect, get_object_or_404 
from django.views.generic import TemplateView, ListView, DetailView, DeleteView, UpdateView, CreateView
from django.views import View
from django.urls import reverse_lazy
from .forms import ItemForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import Item



class ItemIndexView(ListView):
    template_name ='index.html'
    queryset = Item.objects.order_by('-posted_at') 
    context_object_name = 'item_list'
    paginate_by = 9

@method_decorator(login_required, name='dispatch')
class ItemCreateView(CreateView):
    form_class = ItemForm 
    template_name = "post_item.html" 
    success_url = reverse_lazy('market:post_done')

    def form_valid(self, form):
        postdata = form.save(commit=False)
        postdata.seller = self.request.user 
        postdata.save()
        return super().form_valid(form)

class PostSuccessView(TemplateView):
    template_name ='post_success.html'


class ItemCategoryView(ListView):
    template_name = 'index.html'
    context_object_name = 'item_list'
    paginate_by = 9
    def get_queryset(self):
        category_id = self.kwargs['category']
        categories = Item.objects.filter( 
            category = category_id).order_by('-posted_at')
        return categories
    

class ItemUserView(ListView):
    template_name  = 'index.html'
    context_object_name = 'item_list'
    paginate_by = 9
    def get_queryset(self):
        user_id = self.kwargs['user']
        user_list = Item.objects.filter( 
            seller=user_id).order_by('-posted_at')
        return user_list
    

class ItemDetailView(DetailView):
    template_name = 'detail.html'
    model = Item
    context_object_name = 'item_data'

class MyItemPageView(ListView):
    template_name  = 'mypage.html'
    context_object_name = 'item_list'
    paginate_by = 9
    def get_queryset(self):
        queryset = Item.objects.filter( 
            seller=self.request.user).order_by('-posted_at')
        return queryset
    

@method_decorator(login_required, name='dispatch') 
class ItemDeleteView(DeleteView):
    model = Item
    template_name = 'item_delete.html'
    success_url = reverse_lazy('market:mypage')
    def delete(self,request,*args,**kwargs):
        return super().delete(request,*args,**kwargs)
    

@method_decorator(login_required, name='dispatch') 
class ItemUpdateView(UpdateView):
    model = Item
    form_class = ItemForm
    template_name = 'item_update.html' 
    
    def get_success_url(self):
        return reverse_lazy('market:item_detail', kwargs={'pk': self.kwargs['pk']})

class PurchaseSuccessView(TemplateView):
    template_name ='purchase_success.html' 


@method_decorator(login_required, name='dispatch')
class ItemPurchaseView(View):
    def post(self, request, pk, *args, **kwargs):
        item = get_object_or_404(Item, pk=pk)

        if request.user == item.seller:
            return redirect('market:item_detail', pk=pk)
        item.delete()

        return redirect('market:purchase_done')
    