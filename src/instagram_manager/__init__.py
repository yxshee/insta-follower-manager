"""
Instagram Manager Package
A tool for managing Instagram followers and following lists
"""

__version__ = "1.0.0"
__author__ = "Instagram Manager Contributors"

from .instagram_manager import InstagramManager
from .utils import ConfigManager, setup_logger, RateLimiter

__all__ = ['InstagramManager', 'ConfigManager', 'setup_logger', 'RateLimiter']
