from django.urls import path
from .views import *

urlpatterns = [
    path('', ReservationListView.as_view(), name='reservation-list'),
    path('my-reservations/', ReservationPageView.as_view(), name='reservation-page'),
    path('create/<int:book_id>', ReservationCreateView.as_view(), name='reservation-add'),
    path('borrow/<int:pk>/', ReservationBorrowView.as_view(), name='borrow-book'),
    path('return/<int:pk>/', ReservationReturnView.as_view(), name='return-book'),
    path('cancel/<int:pk>/', ReservationCancelView.as_view(), name='cancel-book'),
    path('<int:pk>/', ReservationDetailView.as_view(), name='reservation-detail')
]
