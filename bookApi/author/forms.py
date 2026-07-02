from django import forms
from .models import Author

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter description'
            })
        }