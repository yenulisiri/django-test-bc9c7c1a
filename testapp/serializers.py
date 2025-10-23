from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'operand1', 'operand2', 'operator', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        if data['operator'] == '/' and data['operand2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data

    def create(self, validated_data):
        operand1 = validated_data['operand1']
        operand2 = validated_data['operand2']
        operator = validated_data['operator']

        if operator == '+':
            result = operand1 + operand2
        elif operator == '-':
            result = operand1 - operand2
        elif operator == '*':
            result = operand1 * operand2
        elif operator == '/':
            result = operand1 / operand2
        else:
            raise serializers.ValidationError("Invalid operator.")

        validated_data['result'] = result
        return Calculation.objects.create(**validated_data)