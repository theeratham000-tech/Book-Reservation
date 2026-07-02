from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .forms import AuthorForm
from .models import Author
from django.urls import reverse_lazy
from utils.utils import AdminRequiredMixin

# Create your views here.
class AuthorListView(AdminRequiredMixin, ListView):
    model = Author
    template_name = "author-list.html"
    context_object_name = "authors"

class AuthorCreateView(AdminRequiredMixin, CreateView):
    model = Author
    form_class = AuthorForm
    template_name = "add-author.html"
    success_url = reverse_lazy('admin-page')

class AuthorUpdateView(AdminRequiredMixin, UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = "update-author.html"
    success_url = reverse_lazy('admin-page')

class AuthorDeleteView(AdminRequiredMixin, DeleteView):
    model = Author
    success_url = reverse_lazy('admin-page')