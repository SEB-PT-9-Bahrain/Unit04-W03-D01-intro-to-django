from django.db import models

# ALL FIELDS BY DEFAULT ARE REQUIRED

class Author(models.Model):
    first_name = models.CharField(max_length=80, null=True)
    last_name = models.CharField(max_length=80)
    is_best_seller = models.BooleanField(default=False)
