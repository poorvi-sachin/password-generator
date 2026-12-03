# Password Generator

A simple command-line password generator in Python. It uses the `secrets` module to create cryptographically secure random passwords.

## Features

- Custom password length (default 16)
- Includes lowercase, uppercase, digits, and symbols
- Guarantees at least one character from each selected type

## Usage

```bash
python password_generator.py
```

Example:

```
Password length (default 16): 12
Generated password: Zp4&nR7!aE@c
```

## Use as a module

```python
from password_generator import generate_password

print(generate_password(length=20, use_symbols=False))
```

## Requirements

Python 3.6 or higher. No external libraries needed.

## License

MIT
