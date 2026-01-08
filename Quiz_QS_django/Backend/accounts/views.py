# accounts/views.py
from django.http import HttpResponse
from django.shortcuts import render,redirect
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView
from .forms import SignUpForm,SignInForm
from django.contrib import messages
from django.urls import reverse_lazy
from accounts.models import User
from django.contrib.auth import login
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str

from django.contrib.auth import get_user_model

User = get_user_model()


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'sign_up.html'
    success_url = reverse_lazy('sign-in')

    def form_valid(self, form):
        user = form.save(commit=False)
        user.set_password(form.cleaned_data.get('password1'))
        user.is_active = False
        user.save() 
        messages.success(
            self.request,
            'A confirmation email has been sent. Please check your inbox.'
        )
        return redirect(self.success_url)


class SignInView(LoginView):
    form_class = SignInForm
    template_name = 'sign_in.html'

    def get_success_url(self):
        return reverse_lazy('users:profile') 
    
    


def activate_user(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)

        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            messages.success(request, "Your account has been activated successfully!")
            return redirect('sign-in')
        else:
            return HttpResponse("Invalid activation link or token.")
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        return HttpResponse("Activation link is invalid or expired.")