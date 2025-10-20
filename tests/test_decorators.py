"""Tests for decorators."""

import pytest
import time
from balorg_mine.decorators import (
    log_call, timer, validate_positive, cache_result, retry
)


def test_log_call_decorator():
    """Test that log_call decorator works."""
    @log_call
    def sample_function():
        return "success"
    
    result = sample_function()
    assert result == "success"


def test_timer_decorator():
    """Test that timer decorator works and measures time."""
    @timer
    def slow_function():
        time.sleep(0.01)
        return "done"
    
    result = slow_function()
    assert result == "done"


def test_validate_positive_decorator():
    """Test that validate_positive decorator works."""
    @validate_positive
    def add_numbers(a, b):
        return a + b
    
    # Should work with positive numbers
    result = add_numbers(5, 10)
    assert result == 15
    
    # Should raise error with negative numbers
    with pytest.raises(ValueError):
        add_numbers(-5, 10)


def test_cache_result_decorator():
    """Test that cache_result decorator caches results."""
    call_count = {"count": 0}
    
    @cache_result
    def expensive_function(x):
        call_count["count"] += 1
        return x * 2
    
    # First call
    result1 = expensive_function(5)
    assert result1 == 10
    assert call_count["count"] == 1
    
    # Second call with same argument should use cache
    result2 = expensive_function(5)
    assert result2 == 10
    assert call_count["count"] == 1  # Should not increment


def test_retry_decorator():
    """Test that retry decorator retries on failure."""
    call_count = {"count": 0}
    
    @retry(max_attempts=3)
    def flaky_function():
        call_count["count"] += 1
        if call_count["count"] < 2:
            raise ValueError("Temporary error")
        return "success"
    
    result = flaky_function()
    assert result == "success"
    assert call_count["count"] == 2
