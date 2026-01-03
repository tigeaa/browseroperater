"""
Action execution module for Gemini Computer Use.
Handles all UI actions returned by the model.
"""

import time
import random
from typing import Any, Dict, List, Tuple, Optional
from playwright.sync_api import Page

from .config import Config
from .stealth import bezier_curve, human_like_type_delay, random_delay


class ActionExecutor:
    """
    Executes UI actions from Gemini Computer Use API.
    """
    
    def __init__(self, page: Page, config: Optional[Config] = None):
        """
        Initialize the action executor.
        
        Args:
            page: Playwright page object
            config: Configuration object
        """
        self.page = page
        self.config = config or Config()
        self._last_mouse_pos = (0, 0)
    
    def denormalize_x(self, x: int) -> int:
        """
        Convert normalized x coordinate (0-1000) to actual pixel coordinate.
        
        Args:
            x: Normalized x coordinate (0-1000)
        
        Returns:
            Actual pixel x coordinate
        """
        return int(x / 1000 * self.config.screen_width)
    
    def denormalize_y(self, y: int) -> int:
        """
        Convert normalized y coordinate (0-1000) to actual pixel coordinate.
        
        Args:
            y: Normalized y coordinate (0-1000)
        
        Returns:
            Actual pixel y coordinate
        """
        return int(y / 1000 * self.config.screen_height)
    
    def _human_like_move(self, x: int, y: int) -> None:
        """
        Move mouse to target with human-like movement.
        
        Args:
            x: Target x coordinate
            y: Target y coordinate
        """
        if not self.config.human_like:
            self.page.mouse.move(x, y)
            self._last_mouse_pos = (x, y)
            return
        
        # Generate Bezier curve from last position to target
        start = self._last_mouse_pos
        end = (x, y)
        
        steps = random.randint(15, 30)
        points = bezier_curve(start, end, steps=steps)
        
        # Move along the path
        for point in points:
            self.page.mouse.move(point[0], point[1])
            time.sleep(random.uniform(0.001, 0.005))
        
        self._last_mouse_pos = (x, y)
    
    def _human_like_type(self, text: str) -> None:
        """
        Type text with human-like delays.
        
        Args:
            text: Text to type
        """
        if not self.config.human_like:
            self.page.keyboard.type(text)
            return
        
        for char in text:
            self.page.keyboard.type(char)
            delay_ms = human_like_type_delay()
            time.sleep(delay_ms / 1000)
    
    def execute(self, function_call: Any) -> Dict[str, Any]:
        """
        Execute a single function call from the model.
        
        Args:
            function_call: Function call object from Gemini API
        
        Returns:
            Result dictionary
        """
        fname = function_call.name
        args = dict(function_call.args) if function_call.args else {}
        
        print(f"  → Executing: {fname}")
        
        result = {}
        
        try:
            if fname == "open_web_browser":
                # Browser is already open
                pass
            
            elif fname == "navigate":
                url = args.get("url", "")
                print(f"    📍 Navigating to: {url}")
                self.page.goto(url, wait_until="domcontentloaded")
            
            elif fname == "click_at":
                x = self.denormalize_x(args.get("x", 0))
                y = self.denormalize_y(args.get("y", 0))
                print(f"    🖱️ Clicking at: ({x}, {y})")
                
                # Human-like movement to target
                self._human_like_move(x, y)
                time.sleep(random_delay(50, 150) / 1000)
                
                # Click
                self.page.mouse.click(x, y)
            
            elif fname == "hover_at":
                x = self.denormalize_x(args.get("x", 0))
                y = self.denormalize_y(args.get("y", 0))
                print(f"    🖱️ Hovering at: ({x}, {y})")
                
                self._human_like_move(x, y)
            
            elif fname == "type_text_at":
                x = self.denormalize_x(args.get("x", 0))
                y = self.denormalize_y(args.get("y", 0))
                text = args.get("text", "")
                press_enter = args.get("press_enter", False)
                clear_before = args.get("clear_before_typing", True)
                
                print(f"    ⌨️ Typing at ({x}, {y}): {text[:50]}...")
                
                # Move and click
                self._human_like_move(x, y)
                time.sleep(random_delay(50, 150) / 1000)
                self.page.mouse.click(x, y)
                
                # Clear existing text if needed
                if clear_before:
                    time.sleep(random_delay(100, 200) / 1000)
                    self.page.keyboard.press("Control+A")
                    time.sleep(random_delay(50, 100) / 1000)
                    self.page.keyboard.press("Backspace")
                
                # Type with human-like delay
                time.sleep(random_delay(100, 200) / 1000)
                self._human_like_type(text)
                
                # Press Enter if requested
                if press_enter:
                    time.sleep(random_delay(100, 200) / 1000)
                    self.page.keyboard.press("Enter")
            
            elif fname == "key_combination":
                keys = args.get("keys", "")
                print(f"    ⌨️ Key combination: {keys}")
                
                time.sleep(random_delay(50, 100) / 1000)
                self.page.keyboard.press(keys)
            
            elif fname == "scroll_document":
                direction = args.get("direction", "down")
                print(f"    📜 Scrolling document: {direction}")
                
                delta = 300 if direction == "down" else -300
                self.page.mouse.wheel(0, delta)
            
            elif fname == "scroll_at":
                x = self.denormalize_x(args.get("x", 500))
                y = self.denormalize_y(args.get("y", 500))
                direction = args.get("direction", "down")
                magnitude = args.get("magnitude", 300)
                
                print(f"    📜 Scrolling at ({x}, {y}): {direction}")
                
                self._human_like_move(x, y)
                
                delta = magnitude if direction == "down" else -magnitude
                if direction in ["right", "left"]:
                    self.page.mouse.wheel(delta if direction == "right" else -delta, 0)
                else:
                    self.page.mouse.wheel(0, delta)
            
            elif fname == "go_back":
                print("    ⬅️ Going back")
                self.page.go_back()
            
            elif fname == "go_forward":
                print("    ➡️ Going forward")
                self.page.go_forward()
            
            elif fname == "drag_and_drop":
                x = self.denormalize_x(args.get("x", 0))
                y = self.denormalize_y(args.get("y", 0))
                dest_x = self.denormalize_x(args.get("destination_x", 0))
                dest_y = self.denormalize_y(args.get("destination_y", 0))
                
                print(f"    🖱️ Dragging from ({x}, {y}) to ({dest_x}, {dest_y})")
                
                self._human_like_move(x, y)
                self.page.mouse.down()
                time.sleep(random_delay(100, 200) / 1000)
                self._human_like_move(dest_x, dest_y)
                time.sleep(random_delay(50, 100) / 1000)
                self.page.mouse.up()
            
            elif fname == "wait_5_seconds":
                print("    ⏳ Waiting 5 seconds...")
                time.sleep(5)
            
            elif fname == "search":
                print("    🔍 Opening search...")
                self.page.keyboard.press("Control+K")
            
            else:
                print(f"    ⚠️ Unknown action: {fname}")
                result["warning"] = f"Unknown action: {fname}"
            
            # Wait for page to settle
            try:
                self.page.wait_for_load_state("domcontentloaded", timeout=5000)
            except:
                pass
            
            # Small delay between actions
            time.sleep(random_delay(200, 500) / 1000)
            
        except Exception as e:
            print(f"    ❌ Error: {e}")
            result["error"] = str(e)
        
        return result
    
    def execute_all(self, candidate: Any) -> List[Tuple[str, Dict[str, Any]]]:
        """
        Execute all function calls from a model response.
        
        Args:
            candidate: Model response candidate
        
        Returns:
            List of (action_name, result) tuples
        """
        results = []
        
        # Extract function calls
        function_calls = []
        for part in candidate.content.parts:
            if hasattr(part, 'function_call') and part.function_call:
                function_calls.append(part.function_call)
        
        # Execute each action
        for function_call in function_calls:
            result = self.execute(function_call)
            results.append((function_call.name, result))
        
        return results
