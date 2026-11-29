from django.db import models

# ALL FIELDS BY DEFAULT ARE REQUIRED

class Author(models.Model):
    # author_id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=80, null=True)
    last_name = models.CharField(max_length=80)
    is_best_seller = models.BooleanField(default=False)

    class Meta:
        db_table='authors'
        ordering=['last_name']
