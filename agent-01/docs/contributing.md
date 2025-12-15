# Contributing Guide

Thank you for your interest in contributing to the Agent Project! This guide will help you get started.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for everyone, regardless of:
- Experience level
- Gender identity and expression
- Sexual orientation
- Disability
- Personal appearance
- Body size
- Race
- Ethnicity
- Age
- Religion
- Nationality

### Expected Behavior

- Be respectful and constructive
- Welcome newcomers and help them learn
- Accept constructive criticism gracefully
- Focus on what's best for the community
- Show empathy towards other community members

### Unacceptable Behavior

- Harassment, trolling, or discriminatory comments
- Personal or political attacks
- Public or private harassment
- Publishing others' private information without permission
- Other conduct which could reasonably be considered inappropriate

---

## Getting Started

### Prerequisites

Before contributing, ensure you have:

1. **Python 3.8+** installed
2. **Git** for version control
3. **OpenAI API key** for testing
4. **Text editor or IDE** (VS Code, PyCharm, etc.)

### First-Time Contributors

New to open source? Here are some good first issues:

- **Documentation improvements** - Fix typos, clarify instructions
- **Adding examples** - Share your use cases
- **Writing tests** - Help improve test coverage
- **Bug fixes** - Fix reported issues

Look for issues tagged with `good-first-issue` or `help-wanted`.

---

## Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub first, then:
git clone https://github.com/YOUR-USERNAME/agent-01.git
cd agent-01
```

### 2. Create a Branch

```bash
# Create a feature branch
git checkout -b feature/your-feature-name

# Or for bug fixes
git checkout -b fix/bug-description
```

### 3. Set Up Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements-dev.txt  # If it exists
```

### 4. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your OpenAI API key
# OPENAI_API_KEY=your-key-here
```

### 5. Verify Setup

```bash
# Run the application
python main.py

# Should see successful connection to OpenAI API
```

---

## How to Contribute

### Reporting Bugs

When reporting bugs, include:

1. **Clear title and description**
2. **Steps to reproduce**
   ```
   1. Initialize agent with...
   2. Call agent with...
   3. See error...
   ```
3. **Expected behavior**
4. **Actual behavior**
5. **Environment details**
   - Python version: `python --version`
   - OS: Linux/Windows/Mac
   - Package versions: `pip list`

### Suggesting Features

For feature requests, provide:

1. **Use case** - Why is this needed?
2. **Proposed solution** - How should it work?
3. **Alternatives considered** - Other approaches?
4. **Examples** - Show usage examples

### Adding New Tools

To add a new tool/action:

1. **Define the function** in `utils/tools.py`:
   ```python
   def new_tool(params):
       """
       Description of what the tool does.
       
       Args:
           params: Description of parameters
           
       Returns:
           Description of return value
       """
       # Implementation
       return result
   ```

2. **Register it** in `known_actions`:
   ```python
   known_actions["new_tool"] = new_tool
   ```

3. **Update the prompt** in `utils/prompts.py`:
   ```python
   new_tool:
   e.g. new_tool: example input
   Description of what it does
   ```

4. **Add tests** (see Testing section)

5. **Update documentation**:
   - Add to `docs/api-reference.md`
   - Add examples to `docs/examples.md`

### Improving Documentation

Documentation improvements are always welcome:

- Fix typos or unclear instructions
- Add missing examples
- Improve code comments
- Update outdated information
- Translate documentation

---

## Coding Standards

### Python Style Guide

We follow **PEP 8** style guidelines:

```python
# Good: Clear variable names, proper spacing
def calculate_total_weight(dogs, weight_per_dog):
    """Calculate total weight for multiple dogs."""
    return dogs * weight_per_dog

# Bad: Unclear names, poor formatting
def calc(d,w):
    return d*w
```

### Formatting

- **Indentation**: 4 spaces (no tabs)
- **Line length**: Maximum 79-88 characters
- **Imports**: 
  - Standard library first
  - Third-party libraries second
  - Local imports last
  - Alphabetically sorted within groups

```python
# Good import structure
import os
import sys

import openai
from dotenv import load_dotenv

from config import client
from utils.tools import calculate
```

### Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Variables | `snake_case` | `user_input`, `total_count` |
| Functions | `snake_case` | `calculate_weight()` |
| Classes | `PascalCase` | `Agent`, `ToolRegistry` |
| Constants | `UPPER_SNAKE_CASE` | `DEFAULT_MODEL`, `MAX_TOKENS` |
| Private | `_leading_underscore` | `_internal_method()` |

### Documentation Strings

Use docstrings for all public functions and classes:

```python
def calculate(expression):
    """
    Evaluate a mathematical expression.
    
    Args:
        expression (str): Mathematical expression to evaluate
        
    Returns:
        float: Result of the calculation
        
    Raises:
        ValueError: If expression contains invalid characters
        ZeroDivisionError: If expression involves division by zero
        
    Example:
        >>> calculate("2 + 2")
        4.0
    """
    return eval(expression)
```

### Type Hints

Use type hints for better code clarity:

```python
from typing import List, Dict, Optional

def process_messages(
    messages: List[Dict[str, str]], 
    max_length: Optional[int] = None
) -> str:
    """Process a list of messages."""
    # Implementation
    pass
```

---

## Testing

### Writing Tests

Create test files in a `tests/` directory:

```python
# tests/test_tools.py
import pytest
from utils.tools import calculate, average_dog_weight

def test_calculate():
    """Test basic calculations."""
    assert calculate("2 + 2") == 4
    assert calculate("10 / 2") == 5
    assert calculate("3 * 3") == 9

def test_calculate_complex():
    """Test complex calculations."""
    assert calculate("(10 + 5) * 2") == 30
    assert calculate("2 ** 3") == 8

def test_average_dog_weight():
    """Test dog weight function."""
    assert "37 lbs" in average_dog_weight("Border Collie")
    assert "20 lbs" in average_dog_weight("Scottish Terrier")
    assert "50 lbs" in average_dog_weight("Unknown Breed")

def test_calculate_error():
    """Test calculation error handling."""
    with pytest.raises(ZeroDivisionError):
        calculate("10 / 0")
```

### Running Tests

```bash
# Install pytest
pip install pytest

# Run all tests
pytest

# Run specific test file
pytest tests/test_tools.py

# Run with coverage
pytest --cov=.

# Run with verbose output
pytest -v
```

### Test Coverage

Aim for:
- **Unit tests**: Test individual functions
- **Integration tests**: Test component interactions
- **Edge cases**: Test boundary conditions and errors

---

## Pull Request Process

### Before Submitting

1. **Update your branch**:
   ```bash
   git fetch origin
   git rebase origin/main
   ```

2. **Run tests**:
   ```bash
   pytest
   ```

3. **Check code style**:
   ```bash
   # If you have flake8 installed
   flake8 .
   ```

4. **Update documentation** if needed

5. **Commit changes**:
   ```bash
   git add .
   git commit -m "Add: descriptive commit message"
   ```

### Commit Message Format

Use clear, descriptive commit messages:

```
Type: Brief description (50 chars max)

Detailed explanation if needed (wrap at 72 chars)

- Bullet points for multiple changes
- Reference issues: Fixes #123
```

**Types:**
- `Add:` - New feature
- `Fix:` - Bug fix
- `Update:` - Update existing feature
- `Docs:` - Documentation changes
- `Test:` - Add or update tests
- `Refactor:` - Code restructuring
- `Style:` - Formatting changes

**Examples:**
```
Add: weather tool for city forecasts

Implements a new tool that fetches weather information
for specified cities. Includes mock data for testing.

- Add get_weather() function
- Register in known_actions
- Update system prompt
- Add tests and documentation

Closes #45
```

### Creating Pull Request

1. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Open Pull Request** on GitHub

3. **Fill in the template**:
   - Description of changes
   - Related issues
   - Testing performed
   - Screenshots (if UI changes)

4. **Wait for review**

### Review Process

- Maintainers will review your PR
- Address any requested changes
- Update your branch:
  ```bash
  git add .
  git commit -m "Address review comments"
  git push origin feature/your-feature-name
  ```

### After Merge

1. **Delete your branch**:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. **Update your fork**:
   ```bash
   git checkout main
   git pull origin main
   ```

---

## Development Workflow

### Typical Workflow

1. **Pick an issue** or create one
2. **Discuss approach** in the issue comments
3. **Create a branch** from main
4. **Implement changes** with tests
5. **Update documentation**
6. **Submit Pull Request**
7. **Address review feedback**
8. **Celebrate merge! 🎉**

### Branch Naming

- `feature/add-weather-tool`
- `fix/calculation-error`
- `docs/improve-readme`
- `test/add-agent-tests`

---

## Code Review Guidelines

### As a Contributor

- **Be responsive** to feedback
- **Ask questions** if unclear
- **Be patient** - reviews take time
- **Learn from feedback**

### As a Reviewer

- **Be constructive** and respectful
- **Explain why** changes are needed
- **Suggest alternatives** when possible
- **Approve promptly** when ready

---

## Resources

### Learning Resources

- [Python PEP 8 Style Guide](https://pep8.org/)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Git Basics](https://git-scm.com/book/en/v2)
- [pytest Documentation](https://docs.pytest.org/)

### Project Resources

- [Architecture Overview](./architecture.md)
- [API Reference](./api-reference.md)
- [Usage Examples](./examples.md)

---

## Questions?

- **General questions**: Open a discussion on GitHub
- **Bug reports**: Create an issue
- **Feature ideas**: Create an issue with "enhancement" label
- **Security issues**: Email maintainers privately (don't create public issues)

---

## Recognition

Contributors will be:
- Listed in the project README
- Credited in release notes
- Appreciated by the community! ❤️

Thank you for contributing to make this project better!

---

**Ready to contribute?** Start by checking out the [issues page](../../issues) for tasks to work on.
