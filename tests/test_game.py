"""Tests for game logic."""

import pytest
from balorg_mine.game import Mine, calculate_mining_efficiency, estimate_resource_depth


def test_mine_creation():
    """Test that Mine can be created."""
    mine = Mine(depth=50)
    assert mine.depth == 50
    assert mine.resources_mined == 0
    assert mine.balrog_awakened is False


def test_mine_dig():
    """Test mining operation."""
    mine = Mine(depth=100)
    result = mine.dig(5)
    
    assert "success" in result
    assert "resources" in result
    assert "message" in result
    
    # Resources should be non-negative
    assert result["resources"] >= 0


def test_mine_status():
    """Test getting mine status."""
    mine = Mine(depth=100)
    status = mine.get_status()
    
    assert "depth" in status
    assert "resources_mined" in status
    assert "mine_value" in status
    assert "balrog_awakened" in status
    
    assert status["depth"] == 100
    assert status["resources_mined"] == 0


def test_calculate_mine_value():
    """Test mine value calculation."""
    mine = Mine()
    mine.resources_mined = 10
    
    value = mine.calculate_mine_value()
    assert value == 100  # 10 resources * 10


def test_calculate_mining_efficiency():
    """Test efficiency calculation."""
    efficiency = calculate_mining_efficiency(100, 10.0)
    assert efficiency == 10.0
    
    efficiency_zero = calculate_mining_efficiency(50, 0.0)
    assert efficiency_zero == 0.0


def test_calculate_mining_efficiency_negative():
    """Test that negative values raise error."""
    with pytest.raises(ValueError):
        calculate_mining_efficiency(-10, 5.0)


def test_estimate_resource_depth():
    """Test resource depth estimation."""
    resources = estimate_resource_depth(100)
    
    # Should return a positive integer
    assert isinstance(resources, int)
    assert resources > 0


def test_estimate_resource_depth_caching():
    """Test that resource estimation is cached."""
    # Call with same argument multiple times
    result1 = estimate_resource_depth(50)
    result2 = estimate_resource_depth(50)
    
    # Should return the same cached value
    assert result1 == result2
