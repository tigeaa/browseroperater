"""
Configuration module for Browser Operator
"""

import os
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Config:
    """Configuration for the browser agent."""
    
    # Screen settings
    screen_width: int = 1440
    screen_height: int = 900
    
    # Browser settings
    headless: bool = False
    slow_mo: int = 50  # Milliseconds between actions
    
    # Stealth settings
    stealth_mode: bool = True
    human_like: bool = True
    
    # API settings
    api_key: Optional[str] = None
    model_name: str = "gemini-2.5-computer-use-preview-10-2025"
    
    # Agent settings
    turn_limit: int = 20
    timeout: int = 30000  # milliseconds
    
    # Actions to exclude (if any)
    excluded_actions: List[str] = field(default_factory=list)
    
    # Initial URL to open
    initial_url: str = "https://www.google.com"
    
    def __post_init__(self):
        """Load API key from environment if not provided."""
        if self.api_key is None:
            self.api_key = os.environ.get("GOOGLE_API_KEY")
        
        # Check headless mode from environment
        if os.environ.get("BROWSER_HEADLESS", "").lower() == "true":
            self.headless = True
        
        # Check stealth mode from environment
        if os.environ.get("STEALTH_MODE", "").lower() == "false":
            self.stealth_mode = False
    
    def validate(self) -> bool:
        """Validate the configuration."""
        if not self.api_key:
            raise ValueError(
                "GOOGLE_API_KEY is required. "
                "Set it via environment variable or pass it to Config."
            )
        return True


# Default configuration
default_config = Config()
