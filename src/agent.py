"""
Main Browser Agent module.
Implements the agent loop for Gemini Computer Use.
"""

import time
from typing import Optional, List
from google import genai
from google.genai import types
from google.genai.types import Content, Part

from .config import Config
from .browser import BrowserManager
from .actions import ActionExecutor


class BrowserAgent:
    """
    Browser automation agent using Gemini Computer Use API.
    """
    
    def __init__(self, config: Optional[Config] = None):
        """
        Initialize the browser agent.
        
        Args:
            config: Configuration object
        """
        self.config = config or Config()
        self.config.validate()
        
        # Initialize Gemini client
        self._client = genai.Client(api_key=self.config.api_key)
        
        # Browser manager and action executor (initialized on run)
        self._browser_manager: Optional[BrowserManager] = None
        self._action_executor: Optional[ActionExecutor] = None
        
        # Conversation history
        self._contents: List[Content] = []
    
    def _get_api_config(self) -> types.GenerateContentConfig:
        """
        Get the API configuration for Computer Use.
        
        Returns:
            GenerateContentConfig object
        """
        tools = [
            types.Tool(
                computer_use=types.ComputerUse(
                    environment=types.Environment.ENVIRONMENT_BROWSER,
                    excluded_predefined_functions=self.config.excluded_actions
                )
            )
        ]
        
        return types.GenerateContentConfig(
            tools=tools,
            thinking_config=types.ThinkingConfig(include_thoughts=True),
        )
    
    def _get_function_responses(
        self,
        results: List[tuple]
    ) -> List[Part]:
        """
        Create function response parts for the model.
        
        Args:
            results: List of (action_name, result) tuples
        
        Returns:
            List of FunctionResponse parts
        """
        # Take screenshot
        screenshot_bytes = self._browser_manager.screenshot()
        current_url = self._browser_manager.get_url()
        
        function_responses = []
        
        for name, result in results:
            response_data = {"url": current_url}
            response_data.update(result)
            
            function_responses.append(
                Part(
                    function_response=types.FunctionResponse(
                        name=name,
                        response=response_data,
                    )
                )
            )
        
        # Add screenshot to the last response
        function_responses.append(
            Part.from_bytes(data=screenshot_bytes, mime_type="image/png")
        )
        
        return function_responses
    
    def run(self, task: str, start_url: Optional[str] = None) -> str:
        """
        Run the browser agent to complete a task.
        
        Args:
            task: Natural language description of the task
            start_url: Optional starting URL (uses config default if not provided)
        
        Returns:
            Final response from the agent
        """
        print("=" * 60)
        print("🤖 Browser Agent Starting")
        print("=" * 60)
        print(f"📋 Task: {task}")
        print()
        
        # Set initial URL if provided
        if start_url:
            self.config.initial_url = start_url
        
        # Initialize browser
        self._browser_manager = BrowserManager(self.config)
        page = self._browser_manager.start()
        
        # Initialize action executor
        self._action_executor = ActionExecutor(page, self.config)
        
        try:
            # Get initial screenshot
            print("\n📸 Capturing initial screenshot...")
            initial_screenshot = self._browser_manager.screenshot()
            
            # Initialize conversation
            self._contents = [
                Content(
                    role="user",
                    parts=[
                        Part(text=task),
                        Part.from_bytes(data=initial_screenshot, mime_type="image/png")
                    ]
                )
            ]
            
            # Get API config
            api_config = self._get_api_config()
            
            # Agent loop
            final_response = ""
            
            for turn in range(self.config.turn_limit):
                print(f"\n{'─' * 40}")
                print(f"🔄 Turn {turn + 1}/{self.config.turn_limit}")
                print("💭 Thinking...")
                
                # Generate content
                response = self._client.models.generate_content(
                    model=self.config.model_name,
                    contents=self._contents,
                    config=api_config,
                )
                
                # Check for valid response
                if not response.candidates:
                    print("❌ No response from model")
                    break
                
                candidate = response.candidates[0]
                
                # Add assistant response to history
                self._contents.append(candidate.content)
                
                # Check for function calls
                has_function_calls = any(
                    hasattr(part, 'function_call') and part.function_call
                    for part in candidate.content.parts
                )
                
                if not has_function_calls:
                    # No more actions, agent is done
                    text_parts = [
                        part.text for part in candidate.content.parts
                        if hasattr(part, 'text') and part.text
                    ]
                    final_response = " ".join(text_parts)
                    print("\n✅ Agent completed task!")
                    print(f"📝 Response: {final_response[:500]}...")
                    break
                
                # Execute actions
                print("⚡ Executing actions...")
                results = self._action_executor.execute_all(candidate)
                
                # Get function responses with new screenshot
                print("📸 Capturing new state...")
                function_responses = self._get_function_responses(results)
                
                # Add to conversation
                self._contents.append(
                    Content(role="user", parts=function_responses)
                )
            
            else:
                print(f"\n⚠️ Reached turn limit ({self.config.turn_limit})")
                final_response = "タスクはターン制限に達しました。"
            
            return final_response
            
        finally:
            # Always close the browser
            print("\n" + "=" * 60)
            self._browser_manager.close()
            print("🏁 Agent finished")
            print("=" * 60)
    
    def close(self) -> None:
        """Clean up resources."""
        if self._browser_manager:
            self._browser_manager.close()


def create_agent(
    api_key: Optional[str] = None,
    headless: bool = False,
    stealth: bool = True,
    human_like: bool = True,
) -> BrowserAgent:
    """
    Factory function to create a browser agent.
    
    Args:
        api_key: Gemini API key (uses environment variable if not provided)
        headless: Run browser in headless mode
        stealth: Enable stealth/anti-detection features
        human_like: Enable human-like mouse movement and typing
    
    Returns:
        Configured BrowserAgent instance
    """
    config = Config(
        api_key=api_key,
        headless=headless,
        stealth_mode=stealth,
        human_like=human_like,
    )
    
    return BrowserAgent(config)
