from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_serializer_valid_data(self):
        data = {
            'operand1': 10.0,
            'operand2': 5.0,
            'operator': '+'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.create(serializer.validated_data)
        self.assertEqual(calculation.result, 15.0)
        self.assertEqual(calculation.operand1, 10.0)
        self.assertEqual(calculation.operand2, 5.0)
        self.assertEqual(calculation.operator, '+')
    
    def test_serializer_invalid_data_division_by_zero(self):
        data = {
            'operand1': 10.0,
            'operand2': 0.0,
            'operator': '/'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        with self.assertRaises(ValidationError) as context:
            serializer.validate(data)

        self.assertEqual(str(context.exception.detail["non_field_errors"][0]), "Division by zero is not allowed.")

    def test_serializer_invalid_data_missing_operand(self):
        data = {
            'operand1': 10.0,
            'operator': '/'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operand2', serializer.errors)

    def test_serializer_arithmetic_operations(self):
        operations = {
            '+': 15.0,
            '-': 5.0,
            '*': 50.0,
            '/': 2.0
        }
        for operator, expected_result in operations.items():
            data = {
                'operand1': 10.0,
                'operand2': 5.0,
                'operator': operator
            }
            serializer = CalculationSerializer(data=data)
            self.assertTrue(serializer.is_valid())
            calculation = serializer.create(serializer.validated_data)
            self.assertEqual(calculation.result, expected_result)