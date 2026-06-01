from django.shortcuts import render
from .models import Book, Reader
from django.contrib.auth.decorators import login_required

@login_required
def books(request):
    books = Book.objects.all()

    return render(
        request,
        "books.html",
        {"books": books}
    )

def available_books(request):
    books = Book.objects.filter(is_available=True)

    return render(
        request,
        "available_books.html",
        {"books": books}
    )

def readers(request):
    readers = Reader.objects.all()

    return render(
        request,
        "readers.html",
        {"readers": readers}
    )

def reader_books(request, reader_id):
    reader = Reader.objects.get(id=reader_id)

    return render(
        request,
        "reader_books.html",
        {"reader": reader}
    )