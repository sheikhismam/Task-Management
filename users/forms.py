from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
import re
from tasks.forms import StyledFormMixin
class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name','email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super(UserCreationForm, self).__init__(*args, **kwargs)

        for fieldname in ['username', 'password1', 'password2']:
            self.fields[fieldname].help_text = None
        

class CustomRegisterForm(StyledFormMixin, forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name','email', 'password1', 'confirm_password']

    def clean_password1(self):   # field error
        password1 = self.cleaned_data.get('password1')
        error = []
        if len(password1) < 8:
            error.append("Password must be at least 8 characters long")
        if "abc" in password1:
            error.append('Password should not contain "abc"')
        if not re.search(r'[A-Z]', password1):
            error.append("Password must contain at least one uppercase letter")
        if not re.search(r'[a-z]', password1):
            error.append("Password must contain at least one lowercase letter")
        if not re.search(r'\d', password1):
            error.append("Password must contain at least one digit")
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password1):
            error.append("Password must contain at least one special character")
        
        if error:
            raise forms.ValidationError(error)
        return password1
    
    def clean(self):        # non-field error
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        confirm_password = cleaned_data.get('confirm_password')
        if password1 and confirm_password and password1 != confirm_password:
            raise forms.ValidationError("Password and Confirm Password didn't match")
        
        return cleaned_data 
    
    def clean_email(self):
        email = super().clean().get('email')
        email_exists = User.objects.filter(email=email).exists()
        if email_exists:
            raise forms.ValidationError("Email already exists") 
        return email