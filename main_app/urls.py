from django.urls import path
from . import views


urlpatterns = [
    path('home/',views.homepage),
    path('about/', views.about),
    path('authors/', views.all_authors),
    path('authors/<int:id>/', views.author_details),
    path('authors/create/', views.create_author),
    path('authors/<int:id>/edit', views.update_author),
    path('authors/<int:id>/delete', views.delete_author),
]


