from django.urls import path
from . import views


urlpatterns = [
    path('home/',views.homepage),
    path('about/', views.about),
    path('authors/', views.all_authors),
    path('authors/<int:id>/', views.author_details),
    # path('authors/create/', views.create_author),
    # path('authors/<int:id>/edit', views.update_author),
    path('authors/<int:id>/delete', views.delete_author),

    path('books/create/', views.CreateBookView.as_view()),
    path('books/', views.BookListView.as_view()),
    path('books/<int:book_id>/edit', views.BookUpdateView.as_view()),


# Class Based Views
    path('authors/create/', views.CreateAuthorView.as_view()),
    path('authors/<int:id>/edit', views.updateAuthorView.as_view()),
    path('sign-up/', views.SignUpView.as_view()),


]


