from django.db import models

# Create your models here.
class Drug(models.Model):
    name = models.CharField(max_length=100)
    manufacturer = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    stock = models.PositiveIntegerField(default=0)
    description = models.TextField(
        blank=True,
        null=True
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'drugs'
        ordering = ['name']

    def str(self):
        return self.name
