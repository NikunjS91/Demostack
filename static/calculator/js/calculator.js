// DemoStack Calculator JavaScript

let currentExpression = '';
let lastResult = '';

// Get CSRF token from cookies
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const csrftoken = getCookie('csrftoken');

// Update display
function updateDisplay() {
    const expressionDisplay = document.getElementById('expression');
    const resultDisplay = document.getElementById('result');
    
    expressionDisplay.textContent = currentExpression || '';
    resultDisplay.textContent = lastResult || '0';
}

// Append to display
function appendToDisplay(value) {
    clearError();
    
    // Prevent multiple decimal points in a number
    if (value === '.') {
        const lastNumber = currentExpression.split(/[\+\-\*\/]/).pop();
        if (lastNumber.includes('.')) {
            return;
        }
    }
    
    // Prevent multiple operators in a row (except minus for negative numbers)
    const lastChar = currentExpression.slice(-1);
    const operators = ['+', '-', '*', '/'];
    
    if (operators.includes(value) && operators.includes(lastChar)) {
        currentExpression = currentExpression.slice(0, -1);
    }
    
    currentExpression += value;
    updateDisplay();
}

// Clear all
function clearAll() {
    currentExpression = '';
    lastResult = '';
    clearError();
    updateDisplay();
}

// Clear entry (last number)
function clearEntry() {
    const operators = ['+', '-', '*', '/'];
    const parts = currentExpression.split('');
    
    for (let i = parts.length - 1; i >= 0; i--) {
        if (operators.includes(parts[i])) {
            break;
        }
        parts.pop();
    }
    
    currentExpression = parts.join('');
    clearError();
    updateDisplay();
}

// Delete last character
function deleteLast() {
    currentExpression = currentExpression.slice(0, -1);
    clearError();
    updateDisplay();
}

// Calculate result
async function calculate() {
    if (!currentExpression) {
        showError('Please enter an expression');
        return;
    }
    
    clearError();
    
    try {
        const response = await fetch('/calculate/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrftoken
            },
            body: JSON.stringify({
                expression: currentExpression
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            lastResult = data.result;
            currentExpression = data.result;
            updateDisplay();
        } else {
            showError(data.error || 'Calculation error');
        }
    } catch (error) {
        showError('Network error. Please try again.');
        console.error('Error:', error);
    }
}

// Show error message
function showError(message) {
    const errorElement = document.getElementById('error-message');
    errorElement.textContent = message;
    
    // Add shake animation
    const calculator = document.querySelector('.calculator');
    calculator.classList.add('shake');
    
    setTimeout(() => {
        calculator.classList.remove('shake');
    }, 500);
}

// Clear error message
function clearError() {
    const errorElement = document.getElementById('error-message');
    errorElement.textContent = '';
}

// Keyboard support
document.addEventListener('keydown', function(event) {
    const key = event.key;
    
    // Numbers and operators
    if (/[0-9\+\-\*\/\.]/.test(key)) {
        appendToDisplay(key);
        event.preventDefault();
    }
    
    // Enter or equals
    if (key === 'Enter' || key === '=') {
        calculate();
        event.preventDefault();
    }
    
    // Backspace
    if (key === 'Backspace') {
        deleteLast();
        event.preventDefault();
    }
    
    // Escape
    if (key === 'Escape') {
        clearAll();
        event.preventDefault();
    }
});

// Initialize display
updateDisplay();