# URL Validator Project

A simple Python project that validates URLs based on domain and endpoint rules.

## Structure

- `url_validator.py`: Main class with URL validation logic

## How It Works

The `UrlValidator` class has a main entrypoint method `validate_url()` that:

1. **Parses the URL** - Extracts domain and endpoint using a utility function
2. **Validates the domain** - Checks that the domain contains at least one dot and is longer than 3 characters
3. **Validates the endpoint** - Ensures the endpoint doesn't contain a hyphen (`-`) character

## Usage

```python
from url_validator import UrlValidator

validator = UrlValidator()
domain_valid, endpoint_valid = validator.validate_url("https://www.example.com/api/users")
print(f"Domain valid: {domain_valid}, Endpoint valid: {endpoint_valid}")
```
