"""
Browser management module with stealth features.
"""

import random
from typing import Optional
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page, Playwright

from .config import Config
from .stealth import apply_stealth, get_random_user_agent


class BrowserManager:
    """
    Manages browser lifecycle with stealth features.
    """
    
    def __init__(self, config: Optional[Config] = None):
        """
        Initialize the browser manager.
        
        Args:
            config: Configuration object
        """
        self.config = config or Config()
        self._playwright: Optional[Playwright] = None
        self._browser: Optional[Browser] = None
        self._context: Optional[BrowserContext] = None
        self._page: Optional[Page] = None
    
    def start(self) -> Page:
        """
        Start the browser and return the page.
        
        Returns:
            Playwright Page object
        """
        print("🌐 Initializing browser...")
        
        self._playwright = sync_playwright().start()
        
        # Browser launch arguments for stealth
        launch_args = [
            "--disable-blink-features=AutomationControlled",
            "--disable-infobars",
            "--disable-dev-shm-usage",
            "--disable-browser-side-navigation",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-setuid-sandbox",
            f"--window-size={self.config.screen_width},{self.config.screen_height}",
        ]
        
        # Add random window position for more human-like behavior
        x_pos = random.randint(0, 100)
        y_pos = random.randint(0, 100)
        launch_args.append(f"--window-position={x_pos},{y_pos}")
        
        # Launch browser
        self._browser = self._playwright.chromium.launch(
            headless=self.config.headless,
            slow_mo=self.config.slow_mo,
            args=launch_args,
        )
        
        # Create context with viewport and user agent
        user_agent = get_random_user_agent()
        
        context_options = {
            "viewport": {
                "width": self.config.screen_width,
                "height": self.config.screen_height
            },
            "user_agent": user_agent,
            "locale": "ja-JP",
            "timezone_id": "Asia/Tokyo",
            "color_scheme": "light",
            "has_touch": False,
            "is_mobile": False,
            "java_script_enabled": True,
            "bypass_csp": False,
            "ignore_https_errors": True,
        }
        
        # Add geolocation for more realism (Tokyo)
        context_options["geolocation"] = {"latitude": 35.6762, "longitude": 139.6503}
        context_options["permissions"] = ["geolocation"]
        
        self._context = self._browser.new_context(**context_options)
        
        # Apply stealth settings if enabled
        if self.config.stealth_mode:
            print("🕵️ Applying stealth settings...")
            apply_stealth(self._context)
        
        # Create page
        self._page = self._context.new_page()
        
        # Set viewport size
        self._page.set_viewport_size({
            "width": self.config.screen_width,
            "height": self.config.screen_height
        })
        
        # Navigate to initial URL
        if self.config.initial_url:
            print(f"📍 Navigating to {self.config.initial_url}")
            self._page.goto(self.config.initial_url, wait_until="domcontentloaded")
        
        print("✅ Browser ready!")
        return self._page
    
    @property
    def page(self) -> Optional[Page]:
        """Get the current page."""
        return self._page
    
    @property
    def context(self) -> Optional[BrowserContext]:
        """Get the browser context."""
        return self._context
    
    @property
    def browser(self) -> Optional[Browser]:
        """Get the browser instance."""
        return self._browser
    
    def screenshot(self, path: Optional[str] = None) -> bytes:
        """
        Take a screenshot of the current page.
        
        Args:
            path: Optional path to save the screenshot
        
        Returns:
            Screenshot as bytes
        """
        if not self._page:
            raise RuntimeError("Browser not started")
        
        return self._page.screenshot(path=path, type="png")
    
    def get_url(self) -> str:
        """Get the current URL."""
        if not self._page:
            return ""
        return self._page.url
    
    def close(self) -> None:
        """Close the browser and clean up resources."""
        print("🔒 Closing browser...")
        
        if self._page:
            self._page.close()
            self._page = None
        
        if self._context:
            self._context.close()
            self._context = None
        
        if self._browser:
            self._browser.close()
            self._browser = None
        
        if self._playwright:
            self._playwright.stop()
            self._playwright = None
        
        print("👋 Browser closed")
    
    def __enter__(self):
        """Context manager entry."""
        self.start()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
        return False
