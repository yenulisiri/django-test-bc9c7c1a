from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user) #If authentication is required

    def test_calculation_list_create(self):
        url = reverse('calculation-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        data = {'operand1': 10.0, 'operand2': 5.0, 'operator': '+'}
        response = self.client.post(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 15.0)

    def test_calculation_retrieve_update_destroy(self):
        calculation = Calculation.objects.create(operand1=10.0, operand2=5.0, operator='+')
        url = reverse('calculation-retrieve-update-destroy', args=[calculation.pk])

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['operand1'], 10.0)

        updated_data = {'operand1': 20.0, 'operand2': 5.0, 'operator': '*'}
        response = self.client.put(url, data=updated_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db() # Reload object from DB
        self.assertEqual(calculation.operand1, 20.0)
        self.assertEqual(calculation.result, 100.0)

        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_division_by_zero(self):
        url = reverse('calculation-list-create')
        data = {'operand1': 10.0, 'operand2': 0.0, 'operator': '/'}
        response = self.client.post(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Division by zero is not allowed.", str(response.data))

    def test_post_endpoint_invalid_operator(self):
        url = reverse('calculation-list-create')
        data = {'operand1': 10.0, 'operand2': 5.0, 'operator': '^'}
        response = self.client.post(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid operator.", str(response.data))

    def test_post_endpoint_non_numeric_input(self):
        url = reverse('calculation-list-create')
        data = {'operand1': 'ten', 'operand2': 5.0, 'operator': '*'}
        response = self.client.post(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("A valid number is required.", str(response.data["operand1"]))

    def test_arithmetic_operations_via_api(self):
        url = reverse('calculation-list-create')
        operations = {
            '+': 15.0,
            '-': 5.0,
            '*': 50.0,
            '/': 2.0
        }
        for operator, expected_result in operations.items():
            data = {'operand1': 10.0, 'operand2': 5.0, 'operator': operator}
            response = self.client.post(url, data=data, format='json')
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)
            self.assertEqual(response.data['result'], expected_result)

    def test_decimal_numbers_via_api(self):
            url = reverse('calculation-list-create')
            data = {'operand1': 10.5, 'operand2': 2.0, 'operator': '*'}
            response = self.client.post(url, data=data, format='json')
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)
            self.assertEqual(response.data['result'], 21.0)