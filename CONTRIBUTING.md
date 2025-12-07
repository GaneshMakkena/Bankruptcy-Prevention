# 🤝 Contributing Guide

Thank you for your interest in contributing to the Bankruptcy Prevention System! This document provides guidelines for contributing to the project.

---

## Getting Started

### Prerequisites

1. Python 3.9 or higher
2. Git
3. Code editor (VS Code recommended)

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/yourusername/bankruptcy-prevention.git
cd bankruptcy-prevention

# Create virtual environment
python3 -m venv env
source env/bin/activate

# Install dependencies
pip install -r notebooks/requirements.txt

# Install development tools
pip install pytest pytest-cov black flake8
```

---

## Development Workflow

### 1. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

### 2. Make Changes

- Write clean, documented code
- Follow the project's coding style
- Add tests for new functionality

### 3. Run Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=app --cov=utils

# Run specific test file
pytest tests/test_pipeline.py -v
```

### 4. Format Code

```bash
# Format with Black
black app/ utils/ tests/

# Check linting
flake8 app/ utils/ tests/
```

### 5. Commit Changes

```bash
git add .
git commit -m "feat: add your feature description"
```

Use conventional commits:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `test:` - Test updates
- `refactor:` - Code refactoring

### 6. Push and Create PR

```bash
git push origin feature/your-feature-name
```

Open a Pull Request on GitHub.

---

## Project Structure

```
├── app/           # Streamlit application
├── model/         # ML models and metadata
├── notebooks/     # Jupyter notebooks for development
├── tests/         # Test suite
├── utils/         # Utility functions
└── logs/          # Application logs
```

---

## Code Style

### Python Guidelines

- Follow PEP 8
- Use type hints where appropriate
- Document functions with docstrings
- Maximum line length: 100 characters

### Example

```python
def predict_bankruptcy(data: pd.DataFrame) -> dict:
    """
    Predict bankruptcy risk for given input data.
    
    Args:
        data: DataFrame with 6 risk factor columns
        
    Returns:
        Dictionary with prediction and probability scores
    """
    # Implementation
    pass
```

---

## Testing Guidelines

### Writing Tests

1. Place tests in `tests/` directory
2. Name test files `test_*.py`
3. Use pytest fixtures for setup
4. Test both success and error cases

### Example Test

```python
def test_valid_prediction(load_model, valid_input):
    """Test that model produces valid predictions."""
    prediction = load_model.predict(valid_input)
    assert prediction[0] in [0, 1]
```

---

## Areas for Contribution

### Good First Issues

- Add more input validation
- Improve error messages
- Add unit tests
- Update documentation

### Features

- Add new visualization charts
- Implement batch prediction
- Add data export formats
- Create API endpoint

### Bug Fixes

- Check existing issues on GitHub
- Report new bugs with reproducible steps

---

## Documentation

### When to Update

- Adding new features
- Changing existing behavior
- Fixing bugs with user impact

### Files to Update

- `README.md` - For major changes
- `USAGE.md` - For user-facing changes
- `ARCHITECTURE.md` - For technical changes
- Inline docstrings - For code changes

---

## Pull Request Process

1. **Update documentation** for any user-facing changes
2. **Add tests** for new functionality
3. **Ensure all tests pass** locally
4. **Update CHANGELOG** if applicable
5. **Request review** from maintainers

### PR Checklist

- [ ] Tests pass locally
- [ ] Code is formatted with Black
- [ ] Documentation updated
- [ ] Commit messages follow convention
- [ ] No merge conflicts

---

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the problem, not the person
- Help others learn and grow

---

## Questions?

- Open a GitHub issue for bugs or features
- Start a discussion for questions
- Check existing issues before creating new ones

---

Thank you for contributing! 🙏
