from django.urls import path
from .views import ItemListView, ItemCreateView, ItemUpdateView, ItemDeleteView

urlpatterns = [
    path('', ItemListView.as_view(), name='item-list'),
    path('new/', ItemCreateView.as_view(), name='item-create'),
    path('edit/<int:pk>/', ItemUpdateView.as_view(), name='item-update'),
    path('delete/<int:pk>/', ItemDeleteView.as_view(), name='item-delete'),
]
