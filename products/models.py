from django.db import models
from django.urls import reverse


class Book(models.Model):
 
    
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    author = models.CharField(max_length=200, verbose_name="Автор")
    description = models.TextField(verbose_name="Опис книги")
    genre = models.CharField(max_length=100, verbose_name="Жанр", blank=True)
    year = models.IntegerField(verbose_name="Рік видання", null=True, blank=True)
    pages = models.IntegerField(verbose_name="Кількість сторінок", null=True, blank=True)
    isbn = models.CharField(max_length=20, verbose_name="ISBN", blank=True)
    cover_url = models.URLField(blank=True, null=True, verbose_name="URL обкладинки")
    publisher = models.CharField(max_length=200, verbose_name="Видавництво", blank=True)
    copies_available = models.IntegerField(default=1, verbose_name="Доступно примірників")
    is_available = models.BooleanField(default=True, verbose_name="Доступна для видачі")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Додано в бібліотеку")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")
    
    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.author}"
    
    def get_absolute_url(self):
        return reverse('book_detail', kwargs={'pk': self.pk})