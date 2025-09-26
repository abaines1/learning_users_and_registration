from django.shortcuts import render
from basic_app.forms import UserForm, UserProfileInfoForm

from django.urls import reverse
from django.contrib.auth.decorators import login_required

from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect, HttpResponse


# Create your views here.

def index(request):

    return render(request, 'basic_app/index.html')


def register(request):
    
    # Create a variable to track if a person already exists
    registered = False

    # Checking whether or not the request sent is a POST REQUEST meaning it is wanting to write data to a database
    if request.method == "POST":

        # Create instance objects for both UserForm and UserProfileInfoForm
        # request.POST is the dictionary of data submitted to the Form
        # data=request.POST binds the Form instance to the data that the user submitted

        user_form = UserForm(data=request.POST)
        profile_form = UserProfileInfoForm(data=request.POST)

        # Now we need to check if the forms are valid
        if user_form.is_valid() and profile_form.is_valid():

            user = user_form.save()
            # This sends the password to the settings.py file where the password hash is created
            user.set_password(user.password)
            user.save()

            # Now we need to deal with the extra data from UserProfileInfoForm so we can access from the extended User class
            # We do not want to commit the save yet because it can cause issues with data integrity
            profile = profile_form.save(commit=False)
            # This setups the 1:1 relationship from the models
            profile.user = user

            # request.FILES represents a dictionary like object that contains all of the files uploaded in a form via HTTP POST requset
            # The keys to the dictionary are the sames of the input fields in your form
            if 'profile_pic' in request.FILES:
                profile.profile_pic = request.FILES['profile_pic']

            profile.save()
            registered = True
        else:
            print(user_form.errors, profile_form.errors)
    else:
        user_form = UserForm()
        profile_form = UserProfileInfoForm()

    # You must pass in the context dictionary
    return render(request, 'basic_app/registration.html', {'user_form': user_form,
                                                                'profile_form': profile_form,
                                                                 'registered': registered})



def user_login(request):

    # Check if user is trying to login (POST)
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate the user 
        user = authenticate(username=username, password=password)

        # Check if user exists:
        if user:
            if user.is_active:
                login(request, user)
                return HttpResponseRedirect(reverse('basic_app:index'))
            else:
                return HttpResponse('ACCOUNT IS NOT ACTIVE')
            
        else: 
            print('SOMEONE TRIED TO LOGIN AND FAILED')
            print(f"Username: {username} \n Password: {password}")
            return HttpResponse('INVALID LOGIN DETAILS PROVIDED')
    else:
        return render(request, 'basic_app/login.html', {})
    
@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('basic_app:index'))