from django.shortcuts import render, get_object_or_404
from .models import Book, Category
from django.core.paginator import Paginator

def book_list(request):

    books = Book.objects.all()
    categories = Category.objects.all()

    search = request.GET.get("search")
    category_id = request.GET.get("category")

    if search:
        books = books.filter(title__icontains=search)

    if category_id:
        books = books.filter(category_id=category_id)

    paginator = Paginator(books, 6)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    context = {
        "books": page_obj,
        "categories": categories,
        "page_obj": page_obj,
    }

    return render(
        request,
        "books/book_list.html",
        context
    )

def book_detail(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    return render(
        request,
        "books/book_detail.html",
        {"book": book}
    )