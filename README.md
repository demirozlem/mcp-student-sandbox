# MCP Student Sandbox - Educational Code Quality Project

A comprehensive learning sandbox demonstrating **code quality, security best practices, and refactoring techniques** through real-world examples.

---

## 📋 Project Overview

This educational project contains **4 Python modules** that illustrate common programming challenges and their solutions:

| File | Category | Purpose |
|------|----------|---------|
| `mystery_module.py` | **Algorithm** | Quadratic equation solver demonstrating mathematical functions & naming conventions |
| `failing_calculator.py` | **Error Handling** | Division operations showing edge case handling & arithmetic resilience |
| `spaghetti_logic.py` | **Clean Code** | Before/after refactoring example: separating concerns & improving maintainability |
| `secret_leak.py` | **Security** | Critical security vulnerability: hardcoded secrets & environment-based solutions |

---

## 📁 Project Structure

```
mcp-student-sandbox/
├── README.md                          # 📖 This file - Project documentation
├── mystery_module.py                  # 🧮 Quadratic equation solver
├── failing_calculator.py              # 🧪 Error handling example
├── spaghetti_logic.py                 # ♻️ Clean code refactoring
├── secret_leak.py                     # 🔐 Security vulnerability & fix
└── SECURITY_ISSUE_TEMPLATE.md         # 📋 Security issue reporting template
```

---

## 🔧 Module Details

### 1. `mystery_module.py` - Quadratic Equation Solver
**Learning Focus:** Mathematical algorithms, naming conventions, documentation

**What It Does:**
- Solves quadratic equations of the form: **ax² + bx + c = 0**
- Uses the **quadratic formula** with discriminant analysis
- Returns two real solutions or `None` if no real solutions exist

**Key Improvements:**
- ✅ Renamed `fn_x()` → `solve_quadratic_equation()` (descriptive naming)
- ✅ Renamed `d` → `discriminant` (meaningful variable names)
- ✅ Added comprehensive docstring with formula & examples
- ✅ Added inline comments explaining mathematical logic

**Mathematical Concept:**
```
Discriminant (Δ) = b² - 4ac

If Δ > 0  → Two distinct real solutions
If Δ = 0  → One repeated real solution
If Δ < 0  → No real solutions (complex roots)

Solutions: x = (-b ± √Δ) / 2a
```

**Usage Example:**
```python
from mystery_module import solve_quadratic_equation

# Solve: x² - 3x + 2 = 0
# Solutions: x = 1 or x = 2
roots = solve_quadratic_equation(a=1, b=-3, c=2)
print(roots)  # Output: (2.0, 1.0)

# Solve: x² + 1 = 0 (no real solutions)
roots = solve_quadratic_equation(a=1, b=0, c=1)
print(roots)  # Output: None
```

---

### 2. `failing_calculator.py` - Error Handling Example
**Learning Focus:** Exception handling, edge cases, defensive programming

**What It Does:**
- Calculates **average of ratios** (100/x for each number)
- Demonstrates defensive programming against **division by zero** errors
- Shows graceful handling of invalid inputs

**Error It Handles:**
- ❌ **Problem:** Dividing by zero raises `ZeroDivisionError`
- ✅ **Solution:** Filters out zero values before calculation

**Code:**
```python
def average_ratios(numbers):
    total = 0
    valid_count = 0
    for i in range(len(numbers)):
        if numbers[i] != 0:  # Skip zero values
            total += 100 / numbers[i]
            valid_count += 1
    return total / valid_count if valid_count > 0 else 0

print(average_ratios([10, 5, 0]))  # Output: 19.0
```

**Lessons:**
- Always validate input data before arithmetic operations
- Use conditional checks to prevent runtime exceptions
- Return sensible default values (0 in this case)

---

### 3. `spaghetti_logic.py` - Clean Code Refactoring
**Learning Focus:** Single Responsibility Principle, separation of concerns, testability

**What It Does:**
Demonstrates **before & after** refactoring of business logic:
- ✅ **Separated concerns:** Calculation, formatting, logging, display
- ✅ **Pure functions:** Calculation function has no side effects
- ✅ **Type hints:** Clear function signatures
- ✅ **Documentation:** Comprehensive docstrings
- ✅ **Testability:** Each function can be tested in isolation

**Key Functions:**

| Function | Purpose |
|----------|---------|
| `calculate_values(data)` | Apply price multiplier (pure function) |
| `format_output(values)` | Format numbers as readable strings |
| `log_results(values, file_path)` | Write results to log file |
| `display_results(messages)` | Print to console |
| `process_data(data, ...)` | Orchestrate the workflow |

**Benefits of Refactoring:**
- **Testability:** Each function can be unit tested
- **Reusability:** Functions can be used independently
- **Maintainability:** Changes to one concern don't affect others
- **Readability:** Clear, single purpose for each function

**Usage:**
```python
from spaghetti_logic import process_data

prices = [100, 50, 200]
processed = process_data(prices, enable_logging=True, enable_display=True)
# Calculates prices with 15% tax/markup
# Logs results to "log.txt"
# Displays formatted output: "Total: 115.00", etc.
```

---

### 4. `secret_leak.py` - Security Vulnerability & Fix
**Learning Focus:** Credential management, security best practices, OWASP Top 10

**The Problem (Before):**
```python
❌ VULNERABLE CODE:
AWS_SECRET_KEY = "AKIA_FAKE_KEY_123456789_STUDENT_TEST"

def connect():
    print(f"Connecting with: {AWS_SECRET_KEY}")
```

**Risks:**
- 🔴 **CRITICAL**: Credentials exposed in source code
- 🔴 **Version Control**: Secret remains in Git history forever
- 🔴 **Access**: Anyone with code access sees production credentials
- 🔴 **Compliance**: Violates PCI-DSS, SOC2, GDPR requirements
- 🔴 **Supply Chain**: Can be used for unauthorized AWS access

**The Solution (After):**
```python
✅ SECURE CODE:
import os

def connect():
    aws_secret_key = os.environ["AWS_SECRET_KEY"]
    print(f"Connecting with: {aws_secret_key}")
```

**How to Use:**
```bash
# On Linux/macOS:
export AWS_SECRET_KEY="your_secret_here"
python secret_leak.py

# On Windows (PowerShell):
$env:AWS_SECRET_KEY = "your_secret_here"
python secret_leak.py

# Or use a .env file:
pip install python-dotenv
# Create .env file with: AWS_SECRET_KEY=your_secret_here
python secret_leak.py
```

**Security Best Practices Implemented:**
- ✅ Credentials from environment variables (not code)
- ✅ Secrets never committed to version control
- ✅ Fail-fast: KeyError if env var is missing
- ✅ Support for .env files in development
- ✅ Production-ready for CI/CD secrets injection

---

## 🚀 How to Use This Project

### Setup
```bash
# Clone or download this repository
cd mcp-student-sandbox

# (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# (Optional) Install dependencies
pip install python-dotenv  # For secret_leak.py
```

### Run Individual Modules

**1. Quadratic Equation Solver:**
```bash
python -c "from mystery_module import solve_quadratic_equation; print(solve_quadratic_equation(1, -3, 2))"
# Output: (2.0, 1.0)
```

**2. Failing Calculator:**
```bash
python failing_calculator.py
# Output: 19.0
```

**3. Spaghetti Logic Refactoring:**
```bash
python spaghetti_logic.py
# Output: Formatted prices with logging
```

**4. Secret Leak (Security Example):**
```bash
export AWS_SECRET_KEY="test_key_12345"  # Set environment variable
python secret_leak.py
# Output: Connecting with: test_key_12345
```

---

## 📚 Learning Outcomes

### Code Quality Standards
- ✅ **Naming:** Clear, descriptive variable and function names
- ✅ **Documentation:** Docstrings, comments, type hints
- ✅ **Error Handling:** Defensive programming, edge cases
- ✅ **Single Responsibility:** Each function has one clear purpose
- ✅ **Testability:** Functions designed to be independently testable
- ✅ **Security:** Proper credential management, no hardcoded secrets

### Skills Demonstrated
- 🧮 **Algorithms:** Quadratic formula implementation
- 🛡️ **Security:** Vulnerability identification & remediation
- ♻️ **Refactoring:** Converting spaghetti code to clean architecture
- 📝 **Documentation:** Professional README & docstrings
- 🧪 **Error Handling:** Input validation & exception prevention

---

## ⚠️ Security Considerations

### Never Do This:
```python
❌ PASSWORD = "my_secret_123"           # Hardcoded secret
❌ API_KEY = "sk-1234567890abcdef"     # Visible in source code
❌ print(SECRET_TOKEN)                  # Logs exposed credentials
```

### Always Do This:
```python
✅ API_KEY = os.environ["API_KEY"]      # From environment
✅ with open(".env") as f: load_dotenv() # Load from .env
✅ # Never print sensitive data
```

### .gitignore Example:
```
.env
.env.local
*.secret
.credentials/
```

---

## 🔗 Related References

### Documentation
- [OWASP Top 10: Sensitive Data Exposure](https://owasp.org/www-project-top-ten/)
- [12-Factor App: Configuration & Credentials](https://12factor.net/config)
- [AWS: Managing Credentials](https://docs.aws.amazon.com/general/latest/gr/aws-security-credentials.html)

### Tools & Libraries
- [python-dotenv](https://github.com/theskumar/python-dotenv) - Load environment variables from .env
- [AWS Secrets Manager](https://aws.amazon.com/secrets-manager/) - Centralized credential storage
- [HashiCorp Vault](https://www.vaultproject.io/) - Advanced secrets management
- [pre-commit hooks](https://pre-commit.com/) - Prevent accidental commits of secrets

### Best Practices
- [NIST: Secure Coding Guidelines](https://csrc.nist.gov/)
- [CWE-798: Hardcoded Credentials](https://cwe.mitre.org/data/definitions/798.html)
- [GitHub: Keeping Secrets Safe](https://docs.github.com/en/code-security/secrets)

---

## 📋 File Descriptions

### `README.md` (This File)
Complete project documentation with module details, usage examples, and learning outcomes.

### `SECURITY_ISSUE_TEMPLATE.md`
Template for reporting and tracking security issues in a professional GitHub Issue format.

### `mystery_module.py`
Educational module demonstrating mathematical algorithms with proper naming and documentation.

### `failing_calculator.py`
Edge case handling: shows how to prevent division by zero errors gracefully.

### `spaghetti_logic.py`
Before/after refactoring: demonstrates separation of concerns and clean code principles.

### `secret_leak.py`
Critical security example: hardcoded credentials vulnerability and environment-based solution.

---

## 🎓 Course Context

This project is designed for:
- **Computer Science Students:** Learning code quality and security
- **Bootcamp Graduates:** Understanding professional coding standards
- **Code Reviewers:** Recognizing common mistakes and best practices
- **Security Auditors:** Identifying credential exposure vulnerabilities

---

## 📞 Questions & Support

For questions about specific modules or concepts:
1. Review the **docstrings** in each Python file
2. Check the **comments** explaining logic
3. Refer to the **Learning Outcomes** section
4. Review linked documentation in **References** section

---

## 📄 License

This is an educational project. Feel free to use, modify, and share for learning purposes.

---

**Last Updated:** March 29, 2026  
**Version:** 1.0  
**Status:** ✅ Complete

