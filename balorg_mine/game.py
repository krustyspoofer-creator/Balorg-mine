"""Core game logic for Balorg Mine - all functions fully decorated."""

import random
from .decorators import log_call, timer, validate_positive, cache_result


class Mine:
    """Represents Balrog's mine with fully decorated methods."""
    
    def __init__(self, depth: int = 100):
        self.depth = depth
        self.resources_mined = 0
        self.balrog_awakened = False
    
    @log_call
    @timer
    @validate_positive
    def dig(self, levels: int) -> dict:
        """Dig deeper into the mine."""
        if self.balrog_awakened:
            return {"success": False, "message": "🔥 The Balrog has awakened! You cannot dig further!"}
        
        resources = 0
        for _ in range(levels):
            # Random chance to find resources
            if random.random() > 0.3:
                resources += random.randint(1, 10)
            
            # Chance to awaken the Balrog
            if random.random() < 0.05:
                self.balrog_awakened = True
                break
        
        self.resources_mined += resources
        
        if self.balrog_awakened:
            return {
                "success": False,
                "resources": resources,
                "message": "⚔️  You have awakened the Balrog! Flee!"
            }
        
        return {
            "success": True,
            "resources": resources,
            "message": f"⛏️  Mined {resources} resources"
        }
    
    @log_call
    @cache_result
    def calculate_mine_value(self) -> int:
        """Calculate the total value of the mine."""
        return self.resources_mined * 10
    
    @log_call
    def get_status(self) -> dict:
        """Get current mine status."""
        return {
            "depth": self.depth,
            "resources_mined": self.resources_mined,
            "mine_value": self.calculate_mine_value(),
            "balrog_awakened": self.balrog_awakened
        }


@log_call
@timer
@validate_positive
def calculate_mining_efficiency(resources: int, time_spent: float) -> float:
    """Calculate mining efficiency."""
    if time_spent == 0:
        return 0.0
    return resources / time_spent


@log_call
@cache_result
def estimate_resource_depth(depth: int) -> int:
    """Estimate resources at given depth."""
    # Deeper = more resources (exponential)
    return int(depth * 1.5 + random.randint(0, 20))
