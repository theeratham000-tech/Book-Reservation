from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'
        widgets = {
            'isbn': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter ISBN'
            }),
            'title': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter title'
            }),
            'authors': forms.Select(attrs={
                'class': 'input-field-style px-2'
            }),
            'tags': forms.SelectMultiple(attrs={
                'class': 'input-field-style px-2'
            }),
            'publisher': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter publisher'
            }),
            'published_date': forms.DateInput(attrs={
                'class': 'input-field-style px-2',
                'type': 'date'
            }),
            'copies': forms.NumberInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter copies',
                'min': '0'
            }),
            'description': forms.Textarea(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter description',
                'rows': 4
            }),
            'cover_img': forms.ClearableFileInput(attrs={
                'class': 'file-input w-full bg-white text-black px-2',
                'accept': 'image/*'
            })
        }