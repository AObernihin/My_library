from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import Book


class BookListView(ListView):
   
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'
    paginate_by = 12
    
    def get_queryset(self):
     
        return Book.objects.filter(is_available=True)


class BookDetailView(DetailView):
   
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book'