from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class UserRegisterationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    profile_image = forms.ImageField(required=False)
    
    class Meta:
        model = User
        fields = ["username", "email", 'password1', "password2", "profile_image"]
        
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            # Save profile image manually if provided
            image = self.cleaned_data.get('profile_image')
            if image:
                import os
                from django.core.files.storage import default_storage
                filename = f"profiles/{user.username}_{image.name}"
                default_storage.save(filename, image)
        return user

class UserLoginForm(AuthenticationForm):
    username = forms.EmailField(label="Email", required=True)
    password = forms.CharField(widget=forms.PasswordInput)