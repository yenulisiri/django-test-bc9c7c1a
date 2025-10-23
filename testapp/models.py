from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError


class Calculation(models.Model):
    operand1 = models.FloatField()
    operand2 = models.FloatField()
    operator = models.CharField(max_length=1, choices=[('+', 'Addition'), ('-', 'Subtraction'), ('*', 'Multiplication'), ('/', 'Division')])
    result = models.FloatField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.operator == '/' and self.operand2 == 0:
            raise ValidationError("Division by zero is not allowed.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)