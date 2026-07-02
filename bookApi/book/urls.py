from django.urls import path, include
from .views import *

urlpatterns = [
    path('', BookListView.as_view(), name='book-list'),
    path('add/', BookCreateView.as_view(), name='book-add'),
    path('<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('update/<int:pk>/', BookUpdateView.as_view(), name='book-update'),
    path('delete/<int:pk>/', BookDeleteView.as_view(), name='book-delete')
]
