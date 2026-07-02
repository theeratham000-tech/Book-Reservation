from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .forms import TagForm
from .models import Tag
from django.urls import reverse_lazy
from utils.utils import AdminRequiredMixin

# Create your views here.
class TagListView(AdminRequiredMixin, ListView):
    model = Tag
    template_name = 'tag-list.html'
    context_object_name = 'tags'

class TagCreateView(AdminRequiredMixin, CreateView):
    model = Tag
    form_class = TagForm
    template_name = 'add-tag.html'
    success_url = reverse_lazy('admin-page')

class TagUpdateView(AdminRequiredMixin, UpdateView):
    model = Tag
    form_class = TagForm
    template_name = 'update-tag.html'
    success_url = reverse_lazy('admin-page')

class TagDeleteView(AdminRequiredMixin, DeleteView):
    model = Tag
    success_url = reverse_lazy('admin-page')