from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = ['title', 'author', 'genre', 'year', 'copies_available', 'is_available', 'created_at']
    list_filter = ['is_available', 'genre', 'year']
    search_fields = ['title', 'author', 'description', 'isbn']
    list_editable = ['copies_available', 'is_available']
    ordering = ['-created_at']
    fieldsets = (
        ('Основна інформація', {
            'fields': ('title', 'author', 'description', 'cover_url')
        }),
        ('Деталі', {
            'fields': ('genre', 'year', 'pages', 'isbn', 'publisher')
        }),
        ('Доступність', {
            'fields': ('copies_available', 'is_available')
        }),
    )