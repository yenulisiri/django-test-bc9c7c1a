from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            operand1=10.0,
            operand2=5.0,
            operator='+'
        )
        self.assertEqual(calculation.operand1, 10.0)
        self.assertEqual(calculation.operand2, 5.0)
        self.assertEqual(calculation.operator, '+')

    def test_model_validation(self):
        calculation = Calculation(operand1=10.0, operand2=0.0, operator='/')
        with self.assertRaises(ValidationError) as context:
            calculation.full_clean()  # Triggers clean() and validation

        self.assertEqual(str(context.exception), "[['Division by zero is not allowed.']]")

    def test_model_save(self):
        calculation = Calculation(operand1=10.0, operand2=5.0, operator='+')
        calculation.save()
        self.assertIsNotNone(calculation.timestamp) # Check auto_now_add worked
        
        calculation = Calculation(operand1=10.0, operand2=0.0, operator='/')
        with self.assertRaises(ValidationError) as context:
            calculation.save()
        self.assertEqual(str(context.exception), "[['Division by zero is not allowed.']]")