# Balorg-mine 🔥⛏️

A **fully decorated** Python mining game featuring Balrog's legendary mine! This project demonstrates the power of Python decorators with a fun mining simulation.

## Features

✨ **Fully Decorated Functions** - Every function is enhanced with decorators:
- 🔥 `@log_call` - Logs function calls
- ⏱️ `@timer` - Times function execution
- ✅ `@validate_positive` - Validates input parameters
- 💾 `@cache_result` - Caches function results
- 🔄 `@retry` - Retries failed operations

⛏️ **Mining Game** - Dig deep into Balrog's mine:
- Mine resources at different depths
- Risk awakening the Balrog!
- Calculate mining efficiency
- Track resource values

## Installation

```bash
# Clone the repository
git clone https://github.com/krustyspoofer-creator/Balorg-mine.git
cd Balorg-mine

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

## Usage

Run the game directly:

```bash
python -m balorg_mine.main
```

Or use the installed command:

```bash
balorg-mine
```

### Example Output

```
==================================================
🔥 Welcome to Balrog's Mine! 🔥
==================================================

🔥 Calling get_status
✅ get_status completed
Initial mine status:
  depth: 100
  resources_mined: 0
  mine_value: 0
  balrog_awakened: False

Mining operations:
--- Round 1 ---
🔥 Calling dig
⏱️  dig took 0.0012 seconds
✅ dig completed
Result: ⛏️  Mined 23 resources
```

## Project Structure

```
Balorg-mine/
├── balorg_mine/          # Main package
│   ├── __init__.py       # Package initialization
│   ├── decorators.py     # All decorator implementations
│   ├── game.py           # Core game logic (fully decorated)
│   └── main.py           # Main entry point
├── tests/                # Test suite
│   ├── test_decorators.py
│   └── test_game.py
├── requirements.txt      # Dependencies
├── setup.py             # Package setup
└── README.md            # This file
```

## Running Tests

```bash
# Install test dependencies
pip install pytest

# Run all tests
pytest tests/

# Run with coverage
pytest tests/ -v
```

## Decorators

### @log_call
Logs when functions are called and completed:
```python
@log_call
def my_function():
    return "result"
```

### @timer
Measures and displays execution time:
```python
@timer
def slow_operation():
    # ... long operation
    pass
```

### @validate_positive
Ensures numeric arguments are positive:
```python
@validate_positive
def calculate(x, y):
    return x + y
```

### @cache_result
Caches function results for repeated calls:
```python
@cache_result
def expensive_calculation(n):
    return n ** 2
```

### @retry
Retries function on failure:
```python
@retry(max_attempts=3)
def unreliable_operation():
    # ... might fail
    pass
```

## Development

This project demonstrates best practices for:
- Python decorators
- Function composition
- Code organization
- Testing with pytest
- Package distribution

## License

MIT License - Feel free to dig into this code!

---

*Beware: You might awaken the Balrog! ⚔️*