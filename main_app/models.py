from django.db import models

# ALL FIELDS BY DEFAULT ARE REQUIRED

class Author(models.Model):
    # author_id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=80, null=True)
    last_name = models.CharField(max_length=80)
    is_best_seller = models.BooleanField(default=False)
    middle_name = models.CharField(max_length=20, default='Hamed')

    class Meta:
        db_table='authors'
        ordering=['last_name']

    def __str__(self):
        return self.first_name


class Book(models.Model):
    title = models.CharField(max_length=150)
    published_year = models.PositiveIntegerField()
    in_print = models.BooleanField(default=True)

# ForeignKey (1 to many relationship)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books_written')

    # author.bookss.books_written()

# Many to Many
    # author = models.ManyToManyField

# One to One
    # author = models.OneToOneField