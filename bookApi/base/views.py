from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from user.models import CustomUser
from user.forms import RegisterForm
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from book.models import Book
from book.forms import BookForm
from author.models import Author
from author.forms import AuthorForm
from tag.models import Tag
from tag.forms import TagForm
from reservation.models import Reservation
from utils.utils import AdminRequiredMixin
from django.db.models import Q

# Create your views here.
class UserLoginView(LoginView):
    template_name = "login.html"
    success_url = reverse_lazy('home')

class UserLogoutView(LogoutView):
    next_page = reverse_lazy('login')

class RegisterView(CreateView):
    model = CustomUser
    form_class = RegisterForm
    template_name = "register.html"
    success_url = reverse_lazy('login')

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)

        selected_tag = self.request.GET.get('tag')
        if selected_tag:
            books = Book.objects.filter(
                tags__id=selected_tag,
                copies__gt=0
            ).distinct()
            context['selected_tag'] = int(selected_tag)
        else:
            books = Book.objects.filter(
                copies__gt=0
            )
            context['selected_tag'] = None

        context['books'] = books

        context['tags'] = Tag.objects.all()
        context['reservations'] = Reservation.objects.all()
        return context

class AdminPageView(AdminRequiredMixin, TemplateView):
    template_name = 'admin-page.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        selected_model = self.request.GET.get('model', 'book')

        context['selected_model'] = selected_model
        
        books = Book.objects.all()
        authors = Author.objects.all()
        tags = Tag.objects.all()
        context['users'] = CustomUser.objects.all()
        context['reservations'] = Reservation.objects.all()

        context['book_form'] = BookForm()
        context['author_form'] = AuthorForm()
        context['tag_form'] = TagForm()

        context['book_form_with_data'] = [
            (book, BookForm(instance=book)) for book in books
        ]
        context['author_form_with_data'] = [
            (author, AuthorForm(instance=author)) for author in authors
        ]
        context['tag_form_with_data'] = [
            (tag, TagForm(instance=tag)) for tag in tags
        ]

        return context
    
class SearchResultsView(ListView):
    model = Book
    template_name = 'search-page.html'
    context_object_name = 'search_list'

    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)

        context['tags'] = Tag.objects.all()
        context['reservations'] = Reservation.objects.all()
        return context

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Book.objects.filter(
                Q(title__icontains=query) | Q(authors__name__icontains=query) | Q(isbn__icontains=query) | Q(tags__name__icontains=query)
            ).distinct()
        return Book.objects.none()