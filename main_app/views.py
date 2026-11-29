from django.http import HttpResponse
from django.shortcuts import render

# First parameter of function views is always request
def homepage(request) -> HttpResponse:
    return render(request,'homepage.html',
        {'my_name':'Omar',
        'is_logged_in':False,
        'students': ['Ahmed','Yusef','Ali']}
        )