# accounts/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from .models import User

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password1', 'password2']
        
    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = (
                'w-full px-4 py-2 border-b-2 border-gray-300 '
                'focus:border-purple-500 outline-none transition duration-300 text-gray-700'
            )


class SignInForm(AuthenticationForm):
    username = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            'class': 'w-full border border-gray-300 rounded-full px-5 py-3 focus:ring-2 focus:ring-teal-400 focus:outline-none',
            'placeholder': 'Enter your email'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'w-full border border-gray-300 rounded-full px-5 py-3 focus:ring-2 focus:ring-teal-400 focus:outline-none',
            'placeholder': 'Enter your password'
        })
    )
