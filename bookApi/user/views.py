from django.shortcuts import render
from django.views.generic import ListView, UpdateView, DeleteView
from .models import CustomUser
from .forms import EditUserForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from utils.utils import AdminRequiredMixin
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
class UserListView(LoginRequiredMixin, ListView):
    model = CustomUser
    template_name = "user-list.html"
    context_object_name = "users"

class ProfileView(LoginRequiredMixin, UpdateView):
    model = CustomUser
    form_class = EditUserForm
    template_name = "profile.html"
    success_url = reverse_lazy('profile')
    def get_object(self):
        return self.request.user

class UserDeleteView(LoginRequiredMixin, DeleteView):
    model = CustomUser
    success_url = reverse_lazy('user-list')