# from django.shortcuts import render, get_object_or_404
#
# from catalog.models import Product
from django.views.generic import TemplateView, ListView, DetailView
from catalog.models import Product

# Create your views here.

# def home(request):
#     return render(request, 'home.html')
#
# def contacts(request):
#     return render(request, 'contacts.html')
#
# def product_list(request):
#     products = Product.objects.all()
#     context = {'products': products}
#     return render(request, 'products_list.html', context)
#
# def products_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     context = {'product': product}
#     return render(request, 'products_detail.html', context)

class HomeView(TemplateView):
    template_name = 'home.html'

class ContactsView(TemplateView):
    template_name = 'contacts.html'

class ProductListView(ListView):
    model = Product
    template_name = 'products_list.html'
    context_object_name = 'products'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products_detail.html'
    context_object_name = 'product'