"""
Rate limiting module to prevent API abuse and detection
"""

import time
import random
from typing import Dict, Any
import logging


class RateLimiter:
    """Handles rate limiting for Instagram API requests"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize rate limiter with configuration
        
        Args:
            config: Rate limiting configuration dictionary
        """
        self.min_delay = config.get('min_delay', 2)
        self.max_delay = config.get('max_delay', 5)
        self.batch_size = config.get('batch_size', 10)
        self.batch_delay = config.get('batch_delay', 30)
        self.action_count = 0
        self.logger = logging.getLogger("instagram_manager")
    
    def wait(self) -> None:
        """
        Wait for a random delay between min_delay and max_delay
        Implements longer delays after batch_size actions
        """
        self.action_count += 1
        
        # Check if we need a batch delay
        if self.action_count % self.batch_size == 0:
            self.logger.info(
                f"Completed batch of {self.batch_size} actions. "
                f"Waiting {self.batch_delay} seconds..."
            )
            time.sleep(self.batch_delay)
        else:
            # Normal delay
            delay = random.uniform(self.min_delay, self.max_delay)
            self.logger.debug(f"Waiting {delay:.2f} seconds...")
            time.sleep(delay)
    
    def reset(self) -> None:
        """Reset action counter"""
        self.action_count = 0
        self.logger.debug("Rate limiter reset")
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get rate limiter statistics
        
        Returns:
            Dictionary with rate limiter stats
        """
        return {
            'total_actions': self.action_count,
            'batches_completed': self.action_count // self.batch_size,
            'min_delay': self.min_delay,
            'max_delay': self.max_delay,
            'batch_size': self.batch_size,
            'batch_delay': self.batch_delay
        }
