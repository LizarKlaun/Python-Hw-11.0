from django.urls import path
from . import views

urlpatterns = [
    path("books/", views.books, name="books"),
    path("available-books/", views.available_books, name="available_books"),
    path("readers/", views.readers, name="readers"),
    path("reader/<int:reader_id>/", views.reader_books, name="reader_books"),
]