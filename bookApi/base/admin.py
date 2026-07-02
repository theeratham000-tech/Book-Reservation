from django.contrib import admin
from book.models import Book
from author.models import Author
from tag.models import Tag
from reservation.models import Reservation
from user.models import CustomUser

# Register your models here.
admin.site.register(Book)
admin.site.register(Author)
admin.site.register(Tag)
admin.site.register(Reservation)
admin.site.register(CustomUser)