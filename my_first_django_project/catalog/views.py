from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product  # Убедись, что Product импортирован
from .forms import ProductForm
from .services import get_products_by_category
from django.core.cache import cache

class MyProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:product_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user  # назначаем владельца
        return super().form_valid(form)

class MyProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:product_list')

    def get_queryset(self):
        return Product.objects.filter(owner=self.request.user)

class HomeView(TemplateView):
    template_name = 'home.html'

class ContactsView(TemplateView):
    template_name = 'contacts.html'

class ProductListView(ListView):
    model = Product
    template_name = 'products_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        cache_key = 'product_list'
        products = cache.get(cache_key)

        if products is None:
            print('Данные взяты из БД')
            products = list(Product.objects.all())
            cache.set(cache_key, products, 60)
        else:
            print('Данные взяты из кеша')

        return products

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products_detail.html'
    context_object_name = 'product'

class ProductsByCategoryView(ListView):
    template_name = 'catalog/products_by_category.html'
    context_object_name = 'products'

    def get_queryset(self):
        category_id = self.kwargs['category_id']
        return get_products_by_category(category_id)

class MyProductDeleteView(DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:product_list')

    def get_queryset(self):
        user = self.request.user

        if user.has_perm('catalog.can_unpublish_product'):
            return Product.objects.all()  # модератор может удалять всё

        return Product.objects.filter(owner=user)  # владелец — только своё