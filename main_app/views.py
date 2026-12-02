from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Author, Book
from .forms import AuthorForm, BookForm

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required

# First parameter of function views is always request
def homepage(request) -> HttpResponse:
    return render(request,'homepage.html',
        {'my_name':'Omar',
        'is_logged_in':False,
        'students': ['Ahmed','Yusef','Ali']}
        )

def about(request):
    return render(request,'about-me.html')

@login_required
def all_authors(request): 
    authors = Author.objects.all()
    return render(request,'authors/all_authors.html',{'authors':authors})

# view function ---> urls ----> template

def author_details(request, id):
    author = Author.objects.get(id=id) # gets the author from db that matches the id
    return render(request, 'authors/author_details.html',{'author':author})

# Full CRUD

# Exercise 1:
# 1. Make an view function for create_author() which should render creat_author.html
# 2. add the view function in your urls as authors/create/
# 3. Create the creat_author.html in your templates and add h1 that says "Create Author"


def create_author(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST) # creates a form and adds the body of the request to the form

        if form.is_valid(): # validates that the form matches the model validation
            author = form.save() # save the instance of author in db that is in the form
            return redirect('/authors')
    form = AuthorForm()
    return render(request, 'authors/author_form.html', {'form':form})


def update_author(request, id):
    author = Author.objects.get(id = id)
    if request.method == 'POST':
        form = AuthorForm(request.POST, instance=author) # creates a form and adds the body of the request to the form

        if form.is_valid(): # validates that the form matches the model validation
            author = form.save() # save the instance of author in db that is in the form
            return redirect('/authors')
    form = AuthorForm(instance=author)
    return render(request, 'authors/author_form.html', {'form':form})


def delete_author(request, id):
    author = Author.objects.get(id=id) # gets the author from db based on id
    author.delete() # deletes the author with the given id
    return redirect('/authors') # redirects the user to /authors


from django.views.generic import CreateView, ListView, UpdateView, DeleteView, DetailView


class CreateAuthorView(CreateView):
    model = Author
    form_class = AuthorForm
    template_name='authors/author_form.html'



class updateAuthorView(UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = 'authors/author_form.html'
    context_object_name = 'author'
    pk_url_kwarg = 'id'


class CreateBookView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name='books/book_form.html'
    success_url = '/authors'


class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'


class BookUpdateView(UpdateView):
    model = Book
    form_class = BookForm
    template_name='books/book_form.html'
    success_url = '/books'
    pk_url_kwarg = 'book_id'


from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  # or your home
