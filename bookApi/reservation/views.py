from datetime import timedelta
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from .models import Reservation
from django.urls import reverse_lazy
from book.models import Book
from django.utils import timezone
from django.contrib.auth.mixins import LoginRequiredMixin
from utils.utils import AdminRequiredMixin

# Create your views here.
class ReservationListView(AdminRequiredMixin, ListView):
    model = Reservation
    template_name = 'reservation-list.html'
    context_object_name = 'reservations'

class ReservationPageView(LoginRequiredMixin, ListView):
    model = Reservation
    template_name = 'reservation-page.html'
    context_object_name = 'reservations'

    def get_queryset(self):
        return Reservation.objects.filter(
            user=self.request.user
        ).order_by('-reserved_at')

class ReservationDetailView(LoginRequiredMixin, DetailView):
    model = Reservation
    template_name = 'reservation-detail.html'

class ReservationCreateView(LoginRequiredMixin, View):
    def get(self, request, book_id):
        book = get_object_or_404(Book, pk=book_id)

        if Reservation.objects.filter(
            user=request.user,
            book=book,
            status=Reservation.Status.PENDING
        ).exists():
            return redirect('book-detail', pk=book.pk)
        
        Reservation.objects.create(
            user=request.user,
            book=book,
            status=Reservation.Status.PENDING
        )

        return redirect('reservation-page')

class ReservationBorrowView(AdminRequiredMixin, UpdateView):
    model = Reservation
    fields = []
    success_url = reverse_lazy('admin-page')

    def post(self, *args, **kwargs):
        pk = kwargs.get('pk')
        reservation = get_object_or_404(Reservation, pk=pk)

        if reservation.status != Reservation.Status.PENDING:
            return redirect('admin-page')

        book = reservation.book

        if book.copies <= 0:
            return redirect('admin-page')

        reservation.status = Reservation.Status.BORROWED
        reservation.due_date = timezone.now() + timedelta(days=14)
        reservation.save()

        book.copies -= 1
        book.save()

        return redirect(self.success_url)

class ReservationReturnView(AdminRequiredMixin, UpdateView):
    model = Reservation
    fields = []
    success_url = reverse_lazy('admin-page')

    def post(self, *args, **kwargs):
        pk = kwargs.get('pk')
        reservation = get_object_or_404(Reservation, pk=pk)
        if reservation.status != Reservation.Status.BORROWED:
            return redirect('admin-page')

        if reservation.status == Reservation.Status.RETURNED:
            return redirect('admin-page')
        
        reservation.status = Reservation.Status.RETURNED
        reservation.returned_at = timezone.now()
        reservation.save()

        book = reservation.book
        book.copies += 1
        book.save()

        return redirect(self.success_url)
    
class ReservationCancelView(LoginRequiredMixin, View):
    def post(self, request, pk):
        reservation = get_object_or_404(
            Reservation,
            pk=pk,
            user=request.user
        )

        if reservation.status == Reservation.Status.PENDING:
            reservation.status = Reservation.Status.CANCELLED
            reservation.save()
            
        return redirect('reservation-page')