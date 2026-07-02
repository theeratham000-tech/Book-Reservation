from django.urls import path, include
from .views import *

urlpatterns = [
    path('', TagListView.as_view(), name='tag-list'),
    path('add/', TagCreateView.as_view(), name='tag-add'),
    path('update/<int:pk>/', TagUpdateView.as_view(), name='tag-update'),
    path('delete/<int:pk>/', TagDeleteView.as_view(), name='tag-delete')
]
