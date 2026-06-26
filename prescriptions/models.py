from django.db import models

# Create your models here.
class Prescription(models.Model):
    patient = models.ForeignKey(
        'patients.Patient',
        on_delete=models.CASCADE,
        related_name='prescriptions'
    )

    doctor = models.ForeignKey(
        'doctors.Doctor',
        on_delete=models.PROTECT,
        related_name='prescriptions'
    )

    prescribed_date = models.DateField(auto_now_add=True)

    notes = models.TextField(
        blank=True,
        null=True
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'prescriptions'
        ordering = ['-prescribed_date']

    def __str__(self):
        return f"Prescription #{self.id} - {self.patient}"