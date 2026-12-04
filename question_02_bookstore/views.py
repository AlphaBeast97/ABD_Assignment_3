from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm
from .models import Book


def book_list(request):
    books = Book.objects.all()
    return render(request, "question_02_bookstore/book_list.html", {"books": books})


def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(request, "question_02_bookstore/book_detail.html", {"book": book})


def book_update(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    form = BookForm(request.POST or None, instance=book)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("bookstore:book_detail", book_id=book.pk)

    return render(
        request,
        "question_02_bookstore/book_form.html",
        {"book": book, "form": form},
    )


def book_delete(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    if request.method == "POST":
        book.delete()
        return redirect("bookstore:book_list")

    return render(
        request,
        "question_02_bookstore/book_confirm_delete.html",
        {"book": book},
    )
