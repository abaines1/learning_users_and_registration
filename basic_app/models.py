from django.db import models
from django.contrib.auth.models import User
# Create your models here.


# User profile info class that inherits from models.Model

class UserProfileInfo(models.Model):
    
    # Creates a relationship between our user and the default User class
    user = models.OneToOneField(User, on_delete=models.CASCADE)


    # Additonal things you want to add that is not already part of the User class
    portfolio_site = models.URLField(blank=True)

    profile_pic = models.ImageField(upload_to='profile_pics', blank=True)


    def __str__(self):

        return self.user.username