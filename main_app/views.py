from django.http import HttpResponse
from django.shortcuts import render
from .models import Author
from .forms import AuthorForm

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
# 1. Make an view function for create_author() which should render creat_author.html
# 2. add the view function in your urls as authors/create/
# 3. Create the creat_author.html in your templates and add h1 that says "Create Author"


def create_author(request):
    form = AuthorForm()
    return render(request, 'create_author.html', {'form':form})