from django import forms
from django.contrib.auth.models import User
from basic_app.models import UserProfileInfo

# UserForm class
class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    # Meta class is used for grabbing fields from the default User model
    class Meta():
        model = User
        fields = ('username', 'email', 'password')


class UserProfileInfoForm(forms.ModelForm):
    class Meta():
        model = UserProfileInfo
        fields = ('portfolio_site', 'profile_pic')
