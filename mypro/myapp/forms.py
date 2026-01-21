

from django import forms
from . models import user
class RegistrationForm(forms.Form):
    name=forms.CharField(max_length=100,label="Full Name")
    email=forms.EmailField(label="Email Address")
    phone=forms.CharField(max_length=15,label="Phone Number")
    password=forms.CharField(widget=forms.PasswordInput(),label="password")