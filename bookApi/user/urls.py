from django.urls import path, include
from .views import *

urlpatterns = [
    path('', UserListView.as_view(), name='user-list'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('delete/<int:pk>', UserDeleteView.as_view(), name='user-delete')
]
