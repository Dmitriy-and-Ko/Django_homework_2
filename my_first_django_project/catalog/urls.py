from django.urls import path
from .views import (
    HomeView, ContactsView,
    ProductListView, ProductDetailView,
    MyProductCreateView, MyProductUpdateView, MyProductDeleteView
)

app_name = "catalog"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("contacts/", ContactsView.as_view(), name="contacts"),

    path("products/", ProductListView.as_view(), name="product_list"),
    path("products/<int:pk>/", ProductDetailView.as_view(), name="product_detail"),
    path("products/create/", MyProductCreateView.as_view(), name="product_create"),
    path("products/<int:pk>/update/", MyProductUpdateView.as_view(), name="product_update"),
    path("products/<int:pk>/delete/", MyProductDeleteView.as_view(), name="product_delete"),
]