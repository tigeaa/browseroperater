"""
Browser Operator - Gemini Computer Use Browser Automation
"""

from .agent import BrowserAgent
from .config import Config
from .browser import BrowserManager
from .actions import ActionExecutor
from .stealth import apply_stealth

__version__ = "1.0.0"
__all__ = ["BrowserAgent", "Config", "BrowserManager", "ActionExecutor", "apply_stealth"]
