# Quick Start Guide - DemoStack Calculator

Welcome to DemoStack! This guide will help you get started quickly.

## 🚀 Getting Started in 3 Steps

### 1. Ensure Virtual Environment is Active
```bash
# macOS/Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 2. Run the Development Server
```bash
python manage.py runserver
```

### 3. Open Your Browser
Navigate to: **http://127.0.0.1:8000/**

That's it! Your calculator is now running.

## 🎯 First Time Setup

If this is your first time running the project:

```bash
# 1. Activate virtual environment
source .venv/bin/activate

# 2. Install dependencies (already done if following installation steps)
pip install -r requirements.txt

# 3. Apply database migrations (already done)
python manage.py migrate

# 4. Run the server
python manage.py runserver
```

## 🎨 What You'll See

- A beautiful gradient-themed calculator interface
- Interactive number pad and operators
- Real-time calculation display
- Smooth animations and transitions

## ⌨️ Quick Tips

### Mouse/Touch
- Click numbers and operators to build expressions
- Click `=` to calculate
- Click `C` to clear everything
- Click `CE` to clear current entry
- Click `⌫` to delete last character

### Keyboard
- **0-9**: Enter numbers
- **+, -, *, /**: Enter operators
- **Enter** or **=**: Calculate result
- **Backspace**: Delete last character
- **Escape**: Clear all

## 🧮 Example Calculations

Try these in the calculator:

```
5 + 3           Result: 8
10 - 4          Result: 6
7 * 6           Result: 42
20 / 4          Result: 5
(5 + 3) * 2     Result: 16
3.14 * 2        Result: 6.28
100 / 3         Result: 33.3333333333
```

## 🔍 Troubleshooting

### Server Won't Start?
- Make sure virtual environment is activated
- Check if port 8000 is available
- Try: `python manage.py runserver 8080` for a different port

### Calculator Not Loading?
- Clear browser cache
- Check browser console for JavaScript errors
- Ensure static files are being served correctly

### Calculation Errors?
- Only use numbers, +, -, *, /, (), and decimal points
- Don't start or end expressions with operators
- Avoid division by zero

## 📚 Next Steps

1. **Explore the Code**
   - Check `calculator/views.py` for backend logic
   - Look at `static/calculator/js/calculator.js` for frontend
   - Review `templates/calculator/calculator.html` for UI structure

2. **Customize**
   - Modify colors in `static/calculator/css/style.css`
   - Add new operations in `calculator/views.py`
   - Enhance UI in the template file

3. **Extend Features**
   - Add scientific calculator functions
   - Implement calculation history
   - Add themes or dark mode
   - Create user accounts for saved calculations

## 🛠️ Development Commands

```bash
# Run tests
python manage.py test calculator

# Create superuser (for admin)
python manage.py createsuperuser

# Access admin panel
# Navigate to: http://127.0.0.1:8000/admin/

# Collect static files (for production)
python manage.py collectstatic

# Check for issues
python manage.py check
```

## 💡 Pro Tips

1. **Keyboard is Faster**: Use keyboard shortcuts for efficient calculation
2. **Expression Building**: Build complex expressions with parentheses
3. **Decimal Precision**: Results are rounded to 10 decimal places
4. **Error Messages**: Read error messages for helpful hints
5. **Responsive**: Resize your browser to see mobile view

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [MDN Web Docs - JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
- [CSS Grid Guide](https://css-tricks.com/snippets/css/complete-guide-grid/)

## 🐛 Found a Bug?

Open an issue in the repository with:
- Description of the bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots (if applicable)

## 🎉 Enjoy Calculating!

Happy calculating with DemoStack! 🧮✨

---

**Need Help?** Check the main README.md for detailed documentation.