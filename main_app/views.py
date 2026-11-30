from django.http import HttpResponse
from django.shortcuts import render
from .models import Author

# First parameter of function views is always request
def homepage(request) -> HttpResponse:
    return render(request,'homepage.html',
        {'my_name':'Omar',
        'is_logged_in':False,
        'students': ['Ahmed','Yusef','Ali']}
        )

def about(request):
    return render(request,'about-me.html')


def all_authors(request): 
    authors = Author.objects.all()
    return render(request,'all_authors.html',{'authors':authors})

# view function ---> urls ----> template

def author_details(request, id):
    author = Author.objects.get(id=id) # gets the author from db that matches the id
    return render(request, 'author_details.html',{'author':author})

# Full CRUD

# Exercise 1:
# 1. Make an about function in the views that should render the about-me.html file
# 2. in the urls.py have it so if the user visits /about the function from step 1 will run
# 3. Create the about-me.html file in the templates and add a h1 in it with some text