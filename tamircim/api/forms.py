from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import User, Job

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['description', 'image', 'location']
        widgets = {
            'location': forms.HiddenInput()
        }
