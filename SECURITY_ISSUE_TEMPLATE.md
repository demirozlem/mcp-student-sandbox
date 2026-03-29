# GitHub Issue Draft

## Title
🔒 SECURITY: Hardcoded AWS Credentials in secret_leak.py

---

## Description

### Summary
A critical security vulnerability has been discovered in `secret_leak.py`. AWS credentials are hardcoded directly in the source code, creating significant security and compliance risks.

### Vulnerability Details

**Severity:** 🔴 CRITICAL

**Type:** Credential Exposure (CWE-798)

**Affected File:** `secret_leak.py`

**Issue Description:**
- AWS secret key is hardcoded as string literal in the source code
- Credentials are printed to console output during execution
- Secrets are exposed in Git history and potentially accessible to unauthorized users
- No environment separation between development, staging, and production credentials

### Security Impact

1. **Immediate Risk:** Anyone with repository access can see production credentials
2. **Compliance Violation:** GDPR, SOC2, PCI-DSS compliance requirements not met
3. **Supply Chain Risk:** Exposed credentials can be used for unauthorized AWS API calls
4. **Audit Trail Exposure:** Console logs may record sensitive information
5. **Compromise Scope:** If this key was real, it would require immediate credential rotation

### Current Vulnerable Code
```python
AWS_SECRET_KEY = "AKIA_FAKE_KEY_123456789_STUDENT_TEST"
def connect():
    print(f"Connecting with: {AWS_SECRET_KEY}")
```

### Root Cause
- Missing implementation of environment variable management
- No .env file configuration in place
- Absence of code review guidelines for credential handling
- Lack of pre-commit hooks to prevent secret commits

---

## Solution

### Phase 1: Immediate Fix
- [x] Refactor code to use environment variables (python-dotenv)
- [x] Create `.env` and `.env.example` files
- [x] Update `.gitignore` to exclude `.env` files
- [x] Remove secret printing from console output

### Phase 2: Long-term Prevention
- [ ] Implement pre-commit hooks with `detect-secrets`
- [ ] Add secret scanning in CI/CD pipeline (GitHub Advanced Security)
- [ ] Update developer guidelines with credential best practices
- [ ] Conduct code audit for other hardcoded secrets
- [ ] Implement centralized secrets management (e.g., AWS Secrets Manager, HashiCorp Vault)

### Phase 3: Post-Incident Actions
- [ ] Rotate AWS credentials immediately if this was a real key
- [ ] Review AWS CloudTrail for unauthorized access
- [ ] Audit repository access logs
- [ ] Monitor for credential misuse

---

## Implementation

### Files Changed
1. **secret_leak.py** - Refactored to use environment variables
2. **.env** - Created with credentials loaded from environment
3. **.env.example** - Template for developers
4. **.gitignore** - Updated to exclude .env files

### How to Use
```bash
# 1. Install dependencies
pip install python-dotenv

# 2. Copy template and configure
cp .env.example .env

# 3. Edit .env with your actual credentials
# AWS_SECRET_KEY=your_secret_here

# 4. Run application (credentials loaded automatically)
python secret_leak.py
```

### Refactored Code Example
```python
import os
from dotenv import load_dotenv

load_dotenv()
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY")

def connect():
    if AWS_SECRET_KEY is None:
        raise ValueError("AWS_SECRET_KEY is not set")
    print("Connecting to AWS with configured credentials...")
```

---

## Testing Checklist

- [ ] Verify `.env` is excluded from Git
- [ ] Test application with valid credentials in `.env`
- [ ] Test application raises error with missing credentials
- [ ] Verify secret key is not logged or printed
- [ ] Check no credentials appear in `git log`
- [ ] Validate deployment doesn't expose env files

---

## Related Issues & References

- **CWE-798:** Use of Hard-Coded Credentials
  https://cwe.mitre.org/data/definitions/798.html

- **OWASP:** Secret Management
  https://owasp.org/www-project-top-ten/

- **GitHub Docs:** Managing secrets in Actions
  https://docs.github.com/en/actions/security-guides/encrypted-secrets

- **Tools for Prevention:**
  - detect-secrets: https://github.com/Yelp/detect-secrets
  - truffleHog: https://github.com/trufflesecurity/trufflehog

---

## Assignments & Labels

**Labels:** 
- `security` 
- `critical` 
- `credential-management` 
- `bug` 
- `infrastructure`

**Priority:** 🔴 CRITICAL

**Deadline:** Immediate (within 24 hours)

**Assignees:** @security-team, @devops-team

---

## Additional Notes

⚠️ **WARNING:** If `AWS_SECRET_KEY` "AKIA_FAKE_KEY_123456789_STUDENT_TEST" is a real credential, it has been compromised and must be rotated immediately.

✅ **Good Practice Reminder:**
- Never commit secrets to version control
- Use environment variables for all credentials
- Implement secret rotation policies
- Enable audit logging for credential access
- Use infrastructure-as-code for secret management
