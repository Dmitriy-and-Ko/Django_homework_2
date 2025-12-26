from django.urls import path
from django.views.decorators.cache import cache_page

from .views import (
    HomeView, ContactsView,
    ProductListView, ProductDetailView,
    MyProductCreateView, MyProductUpdateView, MyProductDeleteView, ProductsByCategoryView
)

app_name = "catalog"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("contacts/", ContactsView.as_view(), name="contacts"),

    path("products/", ProductListView.as_view(), name="product_list"),
    path("products/<int:pk>/", cache_page(60)(ProductDetailView.as_view()), name="product_detail"),
    path("products/create/", MyProductCreateView.as_view(), name="product_create"),
    path("products/<int:pk>/update/", MyProductUpdateView.as_view(), name="product_update"),
    path("products/<int:pk>/delete/", MyProductDeleteView.as_view(), name="product_delete"),
path("categories/<int:category_id>/products/", ProductsByCategoryView.as_view(), name="products_by_category"),

]