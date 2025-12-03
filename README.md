# DemoStack - Django Calculator Application

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Django Version](https://img.shields.io/badge/django-4.2%2B-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A modern, responsive web-based calculator application built with Django framework, featuring a clean UI, real-time calculations, and robust error handling.

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Development](#development)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **Modern UI/UX**: Clean, responsive design with gradient background and smooth animations
- **Basic Arithmetic Operations**: Addition, subtraction, multiplication, and division
- **Real-time Calculation**: AJAX-based calculation without page reload
- **Input Validation**: Comprehensive validation to prevent invalid expressions
- **Error Handling**: User-friendly error messages with visual feedback
- **Keyboard Support**: Full keyboard support for faster input
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Security**: CSRF protection and safe expression evaluation
- **Progressive Enhancement**: Works with JavaScript disabled (basic form fallback)

## 🏗️ Architecture

### System Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        A[Web Browser] --> B[HTML/CSS UI]
        B --> C[JavaScript Calculator Logic]
    end
    
    subgraph "Presentation Layer"
        D[Django Templates]
        E[Static Files CSS/JS]
    end
    
    subgraph "Application Layer"
        F[URL Router]
        F --> G[Calculator View]
        F --> H[Calculate API View]
    end
    
    subgraph "Business Logic Layer"
        I[Expression Validator]
        J[Safe Calculator Engine]
        H --> I
        I --> J
    end
    
    C -->|AJAX Request| H
    G --> D
    D --> E
    J -->|JSON Response| C
    
    style A fill:#667eea
    style B fill:#764ba2
    style F fill:#f093fb
    style G fill:#4facfe
    style H fill:#43e97b
    style I fill:#fa709a
    style J fill:#fee140
```

### Request Flow

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant Django
    participant Views
    participant Calculator
    participant Response

    User->>Browser: Enter Expression
    Browser->>Browser: Validate Input (JS)
    User->>Browser: Click Equals
    Browser->>Django: POST /calculate/
    Django->>Views: Route Request
    Views->>Calculator: safe_calculate(expression)
    
    alt Valid Expression
        Calculator->>Calculator: Validate Characters
        Calculator->>Calculator: Check Operators
        Calculator->>Calculator: Evaluate Expression
        Calculator-->>Views: Return Result
        Views-->>Django: JSON Response (result)
        Django-->>Browser: 200 OK
        Browser-->>User: Display Result
    else Invalid Expression
        Calculator-->>Views: Raise ValueError
        Views-->>Django: JSON Response (error)
        Django-->>Browser: 400 Bad Request
        Browser-->>User: Show Error Message
    end
```

### Application Flow

```mermaid
flowchart TD
    A[Start] --> B[Load Calculator Page]
    B --> C[Display Calculator UI]
    C --> D{User Action}
    
    D -->|Number/Operator| E[Append to Expression]
    E --> F[Update Display]
    F --> D
    
    D -->|Clear| G[Reset Expression]
    G --> F
    
    D -->|Delete| H[Remove Last Char]
    H --> F
    
    D -->|Equals| I[Send AJAX Request]
    I --> J{Backend Validation}
    
    J -->|Valid| K[Calculate Result]
    K --> L[Return JSON Response]
    L --> M[Display Result]
    M --> D
    
    J -->|Invalid| N[Return Error]
    N --> O[Show Error Message]
    O --> D
    
    style A fill:#667eea
    style B fill:#764ba2
    style K fill:#43e97b
    style N fill:#fa709a
    style M fill:#4facfe
```

### Django MVC Pattern

```mermaid
graph LR
    subgraph "Model Layer"
        A[No Models<br/>Stateless App]
    end
    
    subgraph "View Layer"
        B[CalculatorView]
        C[calculate function]
        D[safe_calculate function]
    end
    
    subgraph "Template Layer"
        E[calculator.html]
        F[Static CSS]
        G[Static JavaScript]
    end
    
    subgraph "URL Configuration"
        H[urls.py]
    end
    
    H --> B
    H --> C
    B --> E
    E --> F
    E --> G
    C --> D
    G -->|AJAX| C
    
    style B fill:#4facfe
    style C fill:#43e97b
    style D fill:#f093fb
    style E fill:#fa709a
```

### Data Flow

```mermaid
graph TD
    A[User Input] --> B[JavaScript Validation]
    B --> C{Valid Format?}
    
    C -->|No| D[Show Error]
    D --> A
    
    C -->|Yes| E[AJAX POST Request]
    E --> F[Django URL Router]
    F --> G[calculate View]
    
    G --> H[Parse JSON Body]
    H --> I[Extract Expression]
    I --> J[safe_calculate Function]
    
    J --> K{Validate Characters}
    K -->|Invalid| L[Raise ValueError]
    
    K -->|Valid| M{Check Operators}
    M -->|Invalid| L
    
    M -->|Valid| N[eval Expression]
    N --> O{Check Result}
    
    O -->|Error| L
    L --> P[Return Error JSON]
    P --> Q[Display Error]
    
    O -->|Success| R[Round Result]
    R --> S[Return Success JSON]
    S --> T[Update Display]
    
    style A fill:#667eea
    style E fill:#764ba2
    style J fill:#43e97b
    style N fill:#fee140
    style T fill:#4facfe
    style Q fill:#fa709a
```

## 📁 Project Structure

```
DemoStack/
├── .github/
│   └── copilot-instructions.md    # GitHub Copilot workspace instructions
├── .venv/                          # Python virtual environment
├── calculator/                     # Calculator Django app
│   ├── __init__.py
│   ├── admin.py                   # Admin configuration (unused)
│   ├── apps.py                    # App configuration
│   ├── models.py                  # Models (stateless app)
│   ├── tests.py                   # Unit tests
│   ├── urls.py                    # App URL configuration
│   └── views.py                   # View logic and calculator engine
├── demostack/                      # Django project configuration
│   ├── __init__.py
│   ├── asgi.py                    # ASGI configuration
│   ├── settings.py                # Project settings
│   ├── urls.py                    # Main URL configuration
│   └── wsgi.py                    # WSGI configuration
├── static/                         # Static files
│   └── calculator/
│       ├── css/
│       │   └── style.css          # Calculator styles
│       └── js/
│           └── calculator.js      # Calculator logic
├── templates/                      # HTML templates
│   └── calculator/
│       └── calculator.html        # Main calculator interface
├── manage.py                       # Django management script
├── requirements.txt                # Python dependencies
└── README.md                       # Project documentation
```

## 🛠️ Technology Stack

### Backend
- **Django 4.2+**: Web framework
- **Python 3.8+**: Programming language
- **SQLite**: Database (minimal usage)

### Frontend
- **HTML5**: Markup
- **CSS3**: Styling with modern features (Grid, Flexbox, Animations)
- **JavaScript (ES6+)**: Client-side logic
- **Font Awesome**: Icons

### Development Tools
- **pip**: Package management
- **virtualenv**: Environment isolation
- **Django Dev Server**: Development server

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for cloning)

### Setup Instructions

1. **Clone or Download the Repository**
   ```bash
   cd /Users/nikunjshetye/Desktop/Project-FULL
   ```

2. **Virtual Environment** (Already configured)
   ```bash
   # Activate virtual environment
   source .venv/bin/activate  # On macOS/Linux
   # .venv\Scripts\activate  # On Windows
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Access the Application**
   Open your browser and navigate to:
   ```
   http://127.0.0.1:8000/
   ```

## 💻 Usage

### Web Interface

1. **Basic Operations**
   - Click number buttons to enter digits
   - Click operator buttons (+, -, ×, ÷) for operations
   - Click "=" to calculate the result
   - Click "C" to clear all
   - Click "CE" to clear the current entry
   - Click "⌫" to delete the last character

2. **Keyboard Shortcuts**
   - **Numbers (0-9)**: Enter digits
   - **Operators (+, -, *, /)**: Enter operators
   - **Enter or =**: Calculate result
   - **Backspace**: Delete last character
   - **Escape**: Clear all

### Examples

- **Addition**: `5 + 3` = `8`
- **Subtraction**: `10 - 4` = `6`
- **Multiplication**: `7 * 6` = `42`
- **Division**: `20 / 4` = `5`
- **Complex Expression**: `(5 + 3) * 2` = `16`
- **Decimals**: `3.14 * 2` = `6.28`

## 🔌 API Endpoints

### Calculate Endpoint

**URL**: `/calculate/`  
**Method**: `POST`  
**Content-Type**: `application/json`

**Request Body**:
```json
{
  "expression": "5 + 3 * 2"
}
```

**Success Response** (200 OK):
```json
{
  "result": "11",
  "expression": "5 + 3 * 2"
}
```

**Error Response** (400 Bad Request):
```json
{
  "error": "Invalid mathematical expression"
}
```

### Validation Rules

- Only digits (0-9), operators (+, -, *, /), parentheses, and decimal points are allowed
- Expressions cannot start or end with operators
- Consecutive operators are not allowed (except for negative numbers)
- Division by zero is prevented
- Results exceeding 10^15 are rejected

## 🧪 Testing

### Running Tests

```bash
python manage.py test calculator
```

### Manual Testing Checklist

- [ ] Basic arithmetic operations work correctly
- [ ] Error handling for invalid expressions
- [ ] Division by zero prevention
- [ ] Decimal number calculations
- [ ] Parentheses evaluation
- [ ] Keyboard shortcuts functionality
- [ ] Responsive design on different devices
- [ ] AJAX request/response handling

## 🔧 Development

### Adding New Features

1. **Backend Changes**: Modify `calculator/views.py`
2. **Frontend Logic**: Update `static/calculator/js/calculator.js`
3. **Styling**: Edit `static/calculator/css/style.css`
4. **Templates**: Modify `templates/calculator/calculator.html`

### Code Style

- **Python**: Follow PEP 8 guidelines
- **JavaScript**: Use ES6+ features, camelCase naming
- **CSS**: Use BEM methodology, CSS custom properties

### Debug Mode

The project runs in DEBUG mode by default. For production:

1. Edit `demostack/settings.py`:
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['your-domain.com']
   ```

2. Set up a proper SECRET_KEY
3. Configure static file serving
4. Use a production-grade database

## 📝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## 🙏 Acknowledgments

- Django framework for the robust backend
- Font Awesome for icons
- Modern CSS features for beautiful UI
- The open-source community

## 📧 Contact

For questions or feedback, please open an issue on the repository.

---

**Built with ❤️ using Django and Modern Web Technologies**