"""
Configuration management module
"""

import json
import os
from typing import Dict, List, Any


class ConfigManager:
    """Handles loading and validation of configuration files"""
    
    def __init__(self, config_path: str = "config.json"):
        """
        Initialize the configuration manager
        
        Args:
            config_path: Path to the configuration file
        """
        self.config_path = config_path
        self.config = self.load_config()
        self.validate_config()
    
    def load_config(self) -> Dict[str, Any]:
        """
        Load configuration from JSON file
        
        Returns:
            Dictionary containing configuration
            
        Raises:
            FileNotFoundError: If config file doesn't exist
            json.JSONDecodeError: If config file is invalid JSON
        """
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}\n"
                "Please copy config.example.json to config.json and update it with your credentials."
            )
        
        with open(self.config_path, 'r') as f:
            return json.load(f)
    
    def validate_config(self) -> None:
        """
        Validate required configuration fields
        
        Raises:
            ValueError: If required fields are missing or invalid
        """
        required_fields = ['username', 'password']
        for field in required_fields:
            if field not in self.config or not self.config[field]:
                raise ValueError(f"Missing required field in config: {field}")
            
            # Check if using example values
            if "your_" in str(self.config[field]).lower():
                raise ValueError(
                    f"Please update {field} in config.json with your actual credentials"
                )
        
        # Validate rate limit settings if present
        if 'rate_limit' in self.config:
            rate_limit = self.config['rate_limit']
            if rate_limit.get('min_delay', 0) < 1:
                raise ValueError("min_delay must be at least 1 second")
            if rate_limit.get('max_delay', 0) < rate_limit.get('min_delay', 0):
                raise ValueError("max_delay must be greater than min_delay")
            if rate_limit.get('batch_size', 0) < 1:
                raise ValueError("batch_size must be at least 1")
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a configuration value
        
        Args:
            key: Configuration key (supports dot notation for nested values)
            default: Default value if key doesn't exist
            
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        
        return value
    
    def get_username(self) -> str:
        """Get Instagram username"""
        return self.config['username']
    
    def get_password(self) -> str:
        """Get Instagram password"""
        return self.config['password']
    
    def get_whitelist(self) -> List[str]:
        """Get list of whitelisted usernames"""
        return self.config.get('whitelist', [])
    
    def get_session_file(self) -> str:
        """Get session file path"""
        return self.config.get('session_file', 'session.json')
    
    def get_rate_limit_config(self) -> Dict[str, Any]:
        """Get rate limiting configuration"""
        return self.config.get('rate_limit', {
            'min_delay': 2,
            'max_delay': 5,
            'batch_size': 10,
            'batch_delay': 30
        })
    
    def get_log_level(self) -> str:
        """Get logging level"""
        return self.config.get('log_level', 'INFO')
