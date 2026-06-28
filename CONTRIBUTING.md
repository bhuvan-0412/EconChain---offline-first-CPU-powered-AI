# Contributing to EconChain AI

Thank you for helping build secure, offline economic intelligence systems!

## Code Quality Rules
Before pushing your branch to the local GitLab runner, you must run our code quality check suite locally:

1. **Formatting:** Use `black .` to automatically fix code styling.
2. **Type Checking:** Run `mypy --ignore-missing-imports .` to verify type indicators.
3. **Security Check:** Run `bandit -r . -ll` to scan for security vulnerabilities.

## Semantic Commit Guidelines
We use clean, semantic message headers for all code commits:
* `feat:` for adding brand new features.
* `fix:` for fixing broken code or bugs.
* `chore:` for updating documents or file systems.