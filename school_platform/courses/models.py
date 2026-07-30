from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    # Choices tuple for structured dropdowns
    FORMAT_CHOICES = [
        ('HC', 'Hardcover'),
        ('PB', 'Paperback'),
        ('EB', 'E-Book'),
    ]

    title = models.CharField(max_length=200)
    # Foreign Key establishes a One-to-Many relationship
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    summary = models.TextField()
    isbn = models.CharField('ISBN', max_length=13, unique=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.IntegerField(default=0)
    book_format = models.CharField(max_length=2, choices=FORMAT_CHOICES, default='PB')
    
    # Automatically tracks creation and updates
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Meta class for table configurations
    class Meta:
        ordering = ['-created_at']  # Newest books show up first
        verbose_name = 'Book'
        verbose_name_plural = 'Books'

    # Defines how the object prints in the admin dashboard and shell
    def __str__(self):
        return self.title