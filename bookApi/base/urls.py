from . import views
from django.urls import path, include
from .views import *

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    path('admin-page/', AdminPageView.as_view(), name='admin-page'),
    path('search/', SearchResultsView.as_view(), name='search'),
    path('book/', include('book.urls')),
    path('author/', include('author.urls')),
    path('tag/', include('tag.urls')),
    path('reservation/', include('reservation.urls')),
    path('user/', include('user.urls'))
]
