from django.db import models

# Create your models here.
class Doctor(models.Model):
    SEX_CHOICES = [
            ('male', 'Male'),
            ('female', 'Female'),
        ]
    doctor_id = models.IntegerField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    sex = models.CharField(
        max_length=10,
        choices=SEX_CHOICES
    )
    date_of_birth = models.DateField()
    phone = models.CharField(max_length=20)
    place_of_birth = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'doctors'
        ordering = ['-created']

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"
