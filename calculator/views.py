"""
Calculator views for DemoStack Django Calculator App.
"""
import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.generic import TemplateView
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from decimal import Decimal, InvalidOperation


class CalculatorView(TemplateView):
    """Main calculator view."""
    template_name = 'calculator/calculator.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'DemoStack Calculator'
        return context


@csrf_exempt
def calculate(request):
    """
    Handle calculator operations via AJAX.
    Accepts POST requests with operation data.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            expression = data.get('expression', '').strip()
            
            if not expression:
                return JsonResponse({'error': 'No expression provided'}, status=400)
            
            # Basic validation and calculation
            result = safe_calculate(expression)
            
            return JsonResponse({
                'result': str(result),
                'expression': expression
            })
            
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON data'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Only POST method allowed'}, status=405)


def safe_calculate(expression):
    """
    Safely evaluate mathematical expressions.
    Only allows basic arithmetic operations.
    """
    # Remove spaces and validate characters
    expression = expression.replace(' ', '')
    
    # Only allow digits, operators, and parentheses
    allowed_chars = set('0123456789+-*/().')
    if not all(c in allowed_chars for c in expression):
        raise ValueError('Invalid characters in expression')
    
    # Prevent empty expressions or expressions that start/end with operators
    if not expression or expression[0] in '+-*/' or expression[-1] in '+-*/':
        raise ValueError('Invalid expression format')
    
    # Check for consecutive operators
    operators = '+-*/'
    for i in range(len(expression) - 1):
        if expression[i] in operators and expression[i + 1] in operators:
            if not (expression[i] == '-' and expression[i - 1] in '(+'):  # Allow negative numbers
                raise ValueError('Invalid operator sequence')
    
    try:
        # Use eval with restricted globals for safety
        result = eval(expression, {"__builtins__": {}}, {})
        
        # Handle division by zero
        if result == float('inf') or result == float('-inf'):
            raise ValueError('Division by zero')
        
        # Round to reasonable precision
        if isinstance(result, float):
            if abs(result) > 1e15:
                raise ValueError('Result too large')
            result = round(result, 10)
        
        return result
        
    except ZeroDivisionError:
        raise ValueError('Division by zero')
    except (SyntaxError, ValueError) as e:
        raise ValueError('Invalid mathematical expression')
    except Exception:
        raise ValueError('Calculation error')
