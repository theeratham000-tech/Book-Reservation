from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import CustomUser

class RegisterForm(UserCreationForm):
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'input-field-style px-2',
            'placeholder': 'Enter your password'
        })
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'input-field-style px-2',
            'placeholder': 'Enter your password again' 
        })
    )
    class Meta:
        model = CustomUser
        fields = ["username", "first_name", "last_name", "email", "password1", "password2", "phone_number", "address"]
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder':'Enter your username'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter your firstname'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter your lastname'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter your email'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter your phone number'
            }),
            'address': forms.Textarea(attrs={
                'class': 'input-field-style px-2',
                'placeholder': 'Enter your address'
            })
        }

class EditUserForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ["username", "first_name", "last_name", "email", "phone_number", "address", "profile_img"]
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'input-field-style px-2'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'input-field-style px-2'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'input-field-style px-2'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input-field-style px-2'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'input-field-style px-2'
            }),
            'address': forms.Textarea(attrs={
                'class': 'input-field-style px-2'
            }),
            'profile_img': forms.ClearableFileInput(attrs={
                'class': 'file-input w-full bg-white text-black px-2'
            })
        }