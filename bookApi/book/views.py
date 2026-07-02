from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import BookForm
from .models import Book
from django.urls import reverse_lazy
from utils.utils import AdminRequiredMixin
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
class BookListView(AdminRequiredMixin, ListView):
    model = Book
    template_name = 'admin-page.html'
    context_object_name = 'books'

class BookDetailView(LoginRequiredMixin, DetailView):
    model = Book
    template_name = 'book-detail.html'

class BookCreateView(AdminRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'add-book.html'
    success_url = reverse_lazy('admin-page')

class BookUpdateView(AdminRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'update-book.html'
    success_url = reverse_lazy('admin-page')

class BookDeleteView(AdminRequiredMixin, DeleteView):
    model = Book
    success_url = reverse_lazy('admin-page')