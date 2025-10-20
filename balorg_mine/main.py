"""Main entry point for Balorg Mine game."""

import sys
from .game import Mine, calculate_mining_efficiency, estimate_resource_depth
from .decorators import log_call


@log_call
def main():
    """Run the Balorg Mine game."""
    print("=" * 50)
    print("🔥 Welcome to Balrog's Mine! 🔥")
    print("=" * 50)
    print()
    
    # Create a mine
    mine = Mine(depth=100)
    
    # Initial status
    print("Initial mine status:")
    status = mine.get_status()
    for key, value in status.items():
        print(f"  {key}: {value}")
    print()
    
    # Estimate resources at different depths
    print("Resource estimation:")
    for depth in [10, 50, 100]:
        resources = estimate_resource_depth(depth)
        print(f"  Depth {depth}: ~{resources} resources")
    print()
    
    # Try mining a few times
    print("Mining operations:")
    for round_num in range(1, 4):
        print(f"\n--- Round {round_num} ---")
        result = mine.dig(5)
        print(f"Result: {result['message']}")
        
        if not result['success']:
            print("💀 Game Over!")
            break
    
    # Final status
    print("\n" + "=" * 50)
    print("Final mine status:")
    final_status = mine.get_status()
    for key, value in final_status.items():
        print(f"  {key}: {value}")
    
    # Calculate efficiency (using cached value)
    if mine.resources_mined > 0:
        print("\nCalculating efficiency...")
        efficiency = calculate_mining_efficiency(mine.resources_mined, 1.0)
        print(f"Mining efficiency: {efficiency:.2f} resources/second")
    
    print("=" * 50)
    print("Thanks for playing! ⛏️")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
