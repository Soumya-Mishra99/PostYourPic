from django import forms 
from .models import Pic
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class PicForm(forms.ModelForm):
    class Meta:
        model=Pic
        fields=['text','image']

class UserRegistrationForm(UserCreationForm):
    username=forms.CharField(max_length=100)
    email=forms.EmailField()
    class Meta:
        model=User
        fields=['username','email','password1','password2']