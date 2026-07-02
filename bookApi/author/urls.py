from django.urls import path, include
from .views import *

urlpatterns = [
    path('', AuthorListView.as_view(), name='author-list'),
    path('add/', AuthorCreateView.as_view(), name='author-add'),
    path('update/<int:pk>/', AuthorUpdateView.as_view(), name='author-update'),
    path('delete/<int:pk>/', AuthorDeleteView.as_view(), name='author-delete')
]
