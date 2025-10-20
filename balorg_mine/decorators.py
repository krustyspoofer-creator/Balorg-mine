"""Decorators for the Balorg Mine game - making functions fully decorated."""

import time
import functools
from typing import Callable, Any


def log_call(func: Callable) -> Callable:
    """Decorator to log function calls."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"🔥 Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"✅ {func.__name__} completed")
        return result
    return wrapper


def timer(func: Callable) -> Callable:
    """Decorator to time function execution."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"⏱️  {func.__name__} took {elapsed:.4f} seconds")
        return result
    return wrapper


def validate_positive(func: Callable) -> Callable:
    """Decorator to validate that numeric arguments are positive."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, (int, float)) and arg < 0:
                raise ValueError(f"Argument must be positive, got {arg}")
        result = func(*args, **kwargs)
        return result
    return wrapper


def cache_result(func: Callable) -> Callable:
    """Decorator to cache function results."""
    cache = {}
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Create a cache key from arguments
        key = str(args) + str(kwargs)
        if key in cache:
            print(f"💾 Using cached result for {func.__name__}")
            return cache[key]
        result = func(*args, **kwargs)
        cache[key] = result
        return result
    return wrapper


def retry(max_attempts: int = 3):
    """Decorator to retry a function on failure."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"⚠️  Attempt {attempt + 1} failed: {e}. Retrying...")
                    time.sleep(0.1)
        return wrapper
    return decorator
