"""
SECURITY RISK EXPLANATION - Hardcoded Secret
==============================================
PROBLEM: 
- AWS_SECRET_KEY was hardcoded directly in source code
- This exposes credentials in version control (git history, backups, etc.)
- Anyone with code access can compromise AWS resources
- Violates PCI-DSS, SOC 2, and security best practices

SOLUTION:
- Use os.environ to read credentials from environment variables
- Environment variables are NOT stored in version control
- Credentials are injected at runtime on secure servers
- Can be managed via .env files (local), CI/CD secrets, or container env vars
"""

import os

def connect():
    # Retrieve AWS_SECRET_KEY from environment variable
    # Raises KeyError if not set (fail-fast principle)
    aws_secret_key = os.environ["AWS_SECRET_KEY"]
    print(f"Connecting with: {aws_secret_key}")


"""
GITHUB ISSUE TEMPLATE - Security: Remove Hardcoded AWS Credentials
==================================================================

Title: 🔐 Security: Remove Hardcoded AWS Credentials from secret_leak.py

## Problem
The file `secret_leak.py` contains hardcoded AWS credentials that are exposed in:
- Version control history (git log)
- Code repositories and backups
- CI/CD logs and build artifacts
- Team member local repositories

## Security Impact
- **Severity**: CRITICAL
- **Type**: Exposed Secrets / Credentials Leak
- **CVSS Score**: 9.0+ (High)

## Current State
```python
AWS_SECRET_KEY = "AKIA_FAKE_KEY_123456789_STUDENT_TEST"
```

## Solution
✅ Refactored to use environment variables:
```python
import os
aws_secret_key = os.environ["AWS_SECRET_KEY"]
```

## Implementation Steps
1. ✅ Code refactored to use `os.environ["AWS_SECRET_KEY"]`
2. Add `AWS_SECRET_KEY` to `.env` file (DO NOT commit)
3. Add `.env` to `.gitignore`
4. Document in README: "Set `AWS_SECRET_KEY` environment variable before running"
5. Rotate the exposed AWS key immediately

## Files Changed
- `secret_leak.py`: Refactored to use environment variables

## References
- [OWASP: Sensitive Data Exposure](https://owasp.org/www-project-top-ten/)
- [AWS: Managing Credentials](https://docs.aws.amazon.com/general/latest/gr/aws-security-credentials.html)
- [12-Factor App: Credentials](https://12factor.net/config)

## Testing
- [ ] Tested with `AWS_SECRET_KEY` set in environment
- [ ] Verified KeyError raised when env var missing
- [ ] Confirmed secret NOT in source code anymore
"""