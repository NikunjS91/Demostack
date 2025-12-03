"""
Test suite for DemoStack Calculator application.
Tests both the view logic and calculation engine.
"""
import json
from django.test import TestCase, Client
from django.urls import reverse
from calculator.views import safe_calculate


class CalculatorViewTests(TestCase):
    """Test cases for calculator views."""
    
    def setUp(self):
        """Set up test client."""
        self.client = Client()
    
    def test_calculator_page_loads(self):
        """Test that the calculator page loads successfully."""
        response = self.client.get(reverse('calculator:calculator'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'DemoStack Calculator')
    
    def test_calculator_template_used(self):
        """Test that correct template is used."""
        response = self.client.get(reverse('calculator:calculator'))
        self.assertTemplateUsed(response, 'calculator/calculator.html')


class CalculateAPITests(TestCase):
    """Test cases for the calculate API endpoint."""
    
    def setUp(self):
        """Set up test client."""
        self.client = Client()
        self.url = reverse('calculator:calculate')
    
    def test_basic_addition(self):
        """Test basic addition operation."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '5+3'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['result'], '8')
    
    def test_basic_subtraction(self):
        """Test basic subtraction operation."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '10-4'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['result'], '6')
    
    def test_basic_multiplication(self):
        """Test basic multiplication operation."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '7*6'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['result'], '42')
    
    def test_basic_division(self):
        """Test basic division operation."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '20/4'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['result'], '5.0')
    
    def test_complex_expression(self):
        """Test complex mathematical expression."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '(5+3)*2'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['result'], '16')
    
    def test_decimal_calculation(self):
        """Test calculation with decimal numbers."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '3.14*2'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['result'], '6.28')
    
    def test_empty_expression(self):
        """Test error handling for empty expression."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': ''}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.content)
        self.assertIn('error', data)
    
    def test_invalid_characters(self):
        """Test error handling for invalid characters."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '5+3a'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.content)
        self.assertIn('error', data)
    
    def test_division_by_zero(self):
        """Test error handling for division by zero."""
        response = self.client.post(
            self.url,
            data=json.dumps({'expression': '5/0'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.content)
        self.assertIn('error', data)
    
    def test_get_method_not_allowed(self):
        """Test that GET method is not allowed."""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 405)


class SafeCalculateTests(TestCase):
    """Test cases for the safe_calculate function."""
    
    def test_addition(self):
        """Test addition operation."""
        result = safe_calculate('2+3')
        self.assertEqual(result, 5)
    
    def test_subtraction(self):
        """Test subtraction operation."""
        result = safe_calculate('10-7')
        self.assertEqual(result, 3)
    
    def test_multiplication(self):
        """Test multiplication operation."""
        result = safe_calculate('4*5')
        self.assertEqual(result, 20)
    
    def test_division(self):
        """Test division operation."""
        result = safe_calculate('15/3')
        self.assertEqual(result, 5.0)
    
    def test_parentheses(self):
        """Test expressions with parentheses."""
        result = safe_calculate('(2+3)*4')
        self.assertEqual(result, 20)
    
    def test_nested_parentheses(self):
        """Test expressions with nested parentheses."""
        result = safe_calculate('((2+3)*4)-5')
        self.assertEqual(result, 15)
    
    def test_decimal_numbers(self):
        """Test calculations with decimal numbers."""
        result = safe_calculate('2.5*4')
        self.assertEqual(result, 10.0)
    
    def test_order_of_operations(self):
        """Test order of operations (PEMDAS)."""
        result = safe_calculate('2+3*4')
        self.assertEqual(result, 14)
    
    def test_negative_result(self):
        """Test calculations resulting in negative numbers."""
        result = safe_calculate('5-10')
        self.assertEqual(result, -5)
    
    def test_invalid_characters_raises_error(self):
        """Test that invalid characters raise ValueError."""
        with self.assertRaises(ValueError):
            safe_calculate('5+3a')
    
    def test_empty_expression_raises_error(self):
        """Test that empty expression raises ValueError."""
        with self.assertRaises(ValueError):
            safe_calculate('')
    
    def test_expression_starting_with_operator_raises_error(self):
        """Test that expression starting with operator raises ValueError."""
        with self.assertRaises(ValueError):
            safe_calculate('+5')
    
    def test_expression_ending_with_operator_raises_error(self):
        """Test that expression ending with operator raises ValueError."""
        with self.assertRaises(ValueError):
            safe_calculate('5+')
    
    def test_consecutive_operators_raises_error(self):
        """Test that consecutive operators raise ValueError."""
        with self.assertRaises(ValueError):
            safe_calculate('5++3')
    
    def test_division_by_zero_raises_error(self):
        """Test that division by zero raises ValueError."""
        with self.assertRaises(ValueError):
            safe_calculate('5/0')
    
    def test_result_precision(self):
        """Test that results are rounded to 10 decimal places."""
        result = safe_calculate('10/3')
        # Should be rounded to 10 decimal places
        self.assertEqual(result, 3.3333333333)
