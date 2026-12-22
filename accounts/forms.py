from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class RegistrationForm(UserCreationForm):

    email = forms.EmailField()
    phone = forms.CharField(max_length=15)

    ROLE_CHOICES = [
        ('Organizer', 'Organizer'),
        ('Customer', 'Customer'),
    ]

    role = forms.ChoiceField(choices=ROLE_CHOICES)

    class Meta:
        model = User
        fields = ['username', 'email']