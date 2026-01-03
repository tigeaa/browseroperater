#!/usr/bin/env python3
"""
Browser Operator - CLI Entry Point

Usage:
    python main.py "Your task description"
    python main.py  # Interactive mode
"""

import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file if present
load_dotenv()

from src.agent import BrowserAgent, create_agent
from src.config import Config


def print_banner():
    """Print the application banner."""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   ██████╗ ██████╗  ██████╗ ██╗    ██╗███████╗███████╗██████╗ ║
║   ██╔══██╗██╔══██╗██╔═══██╗██║    ██║██╔════╝██╔════╝██╔══██╗║
║   ██████╔╝██████╔╝██║   ██║██║ █╗ ██║███████╗█████╗  ██████╔╝║
║   ██╔══██╗██╔══██╗██║   ██║██║███╗██║╚════██║██╔══╝  ██╔══██╗║
║   ██████╔╝██║  ██║╚██████╔╝╚███╔███╔╝███████║███████╗██║  ██║║
║   ╚═════╝ ╚═╝  ╚═╝ ╚═════╝  ╚══╝╚══╝ ╚══════╝╚══════╝╚═╝  ╚═╝║
║                                                              ║
║   🤖 Browser Operator - Gemini Computer Use                  ║
║   🌐 AI-Powered Browser Automation                           ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)


def check_api_key() -> bool:
    """Check if API key is set."""
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("❌ Error: GOOGLE_API_KEY environment variable is not set.")
        print()
        print("Please set your API key:")
        print("  Windows (PowerShell): $env:GOOGLE_API_KEY = 'your-key'")
        print("  Windows (cmd):        set GOOGLE_API_KEY=your-key")
        print("  Linux/Mac:            export GOOGLE_API_KEY='your-key'")
        print()
        print("Get your API key at: https://aistudio.google.com/app/apikey")
        return False
    return True


def interactive_mode():
    """Run in interactive mode."""
    print("🎮 Interactive Mode")
    print("Type your task and press Enter. Type 'quit' or 'exit' to stop.")
    print()
    
    while True:
        try:
            task = input("📝 Task: ").strip()
            
            if not task:
                continue
            
            if task.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            # Create agent and run task
            agent = create_agent()
            result = agent.run(task)
            
            print()
            print("=" * 60)
            print("📌 Result:")
            print(result)
            print("=" * 60)
            print()
            
        except KeyboardInterrupt:
            print("\n👋 Interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            print()


def main():
    """Main entry point."""
    print_banner()
    
    # Check API key
    if not check_api_key():
        sys.exit(1)
    
    # Get task from command line or run interactive mode
    if len(sys.argv) > 1:
        task = " ".join(sys.argv[1:])
        print(f"📋 Task: {task}")
        print()
        
        agent = create_agent()
        result = agent.run(task)
        
        print()
        print("=" * 60)
        print("📌 Final Result:")
        print(result)
        print("=" * 60)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
