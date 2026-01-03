"""
Stealth module for anti-detection features.
Makes the browser appear more human-like and avoid bot detection.
"""

import random
import math
from typing import Tuple, List
from playwright.sync_api import Page, BrowserContext


# Realistic User Agents
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
]


# Stealth JavaScript to inject
STEALTH_SCRIPTS = """
// Override navigator.webdriver
Object.defineProperty(navigator, 'webdriver', {
    get: () => undefined,
});

// Override navigator.plugins
Object.defineProperty(navigator, 'plugins', {
    get: () => {
        const plugins = [
            {
                description: "Portable Document Format",
                filename: "internal-pdf-viewer",
                name: "Chrome PDF Plugin",
            },
            {
                description: "Portable Document Format",
                filename: "mhjfbmdgcfjbbpaeojofohoefgiehjai",
                name: "Chrome PDF Viewer",
            },
            {
                description: "",
                filename: "internal-nacl-plugin",
                name: "Native Client",
            },
        ];
        plugins.refresh = () => {};
        plugins.item = (index) => plugins[index] || null;
        plugins.namedItem = (name) => plugins.find(p => p.name === name) || null;
        return plugins;
    },
});

// Override navigator.languages
Object.defineProperty(navigator, 'languages', {
    get: () => ['ja-JP', 'ja', 'en-US', 'en'],
});

// Override navigator.language
Object.defineProperty(navigator, 'language', {
    get: () => 'ja-JP',
});

// Override navigator.platform
Object.defineProperty(navigator, 'platform', {
    get: () => 'Win32',
});

// Override navigator.hardwareConcurrency
Object.defineProperty(navigator, 'hardwareConcurrency', {
    get: () => 8,
});

// Override navigator.deviceMemory
Object.defineProperty(navigator, 'deviceMemory', {
    get: () => 8,
});

// Chrome runtime mock
window.chrome = {
    runtime: {},
    loadTimes: function() {},
    csi: function() {},
    app: {},
};

// Permissions mock
const originalQuery = window.navigator.permissions.query;
window.navigator.permissions.query = (parameters) => (
    parameters.name === 'notifications' ?
        Promise.resolve({ state: Notification.permission }) :
        originalQuery(parameters)
);

// WebGL vendor/renderer spoofing
const getParameterProxyHandler = {
    apply: function(target, ctx, args) {
        const param = args[0];
        const params = {
            37445: 'Google Inc. (NVIDIA)',
            37446: 'ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 Direct3D11 vs_5_0 ps_5_0, D3D11)',
        };
        if (param in params) {
            return params[param];
        }
        return Reflect.apply(target, ctx, args);
    }
};

try {
    const canvas = document.createElement('canvas');
    const gl = canvas.getContext('webgl') || canvas.getContext('experimental-webgl');
    if (gl) {
        const getParameter = gl.getParameter.bind(gl);
        gl.getParameter = new Proxy(getParameter, getParameterProxyHandler);
    }
} catch (e) {}

// Prevent iframe detection
try {
    Object.defineProperty(HTMLIFrameElement.prototype, 'contentWindow', {
        get: function() {
            return window;
        }
    });
} catch (e) {}

// Console.debug override to prevent fingerprinting
const originalDebug = console.debug;
console.debug = function() {
    if (arguments[0] && typeof arguments[0] === 'string' && 
        arguments[0].includes('contentDocument')) {
        return;
    }
    return originalDebug.apply(console, arguments);
};
"""


def apply_stealth(context: BrowserContext) -> None:
    """
    Apply stealth settings to a browser context.
    
    Args:
        context: Playwright browser context
    """
    # Add init script to all pages
    context.add_init_script(STEALTH_SCRIPTS)


def get_random_user_agent() -> str:
    """Get a random realistic user agent."""
    return random.choice(USER_AGENTS)


def bezier_curve(
    start: Tuple[float, float],
    end: Tuple[float, float],
    control1: Tuple[float, float] = None,
    control2: Tuple[float, float] = None,
    steps: int = 50
) -> List[Tuple[int, int]]:
    """
    Generate points along a cubic Bezier curve for natural mouse movement.
    
    Args:
        start: Starting point (x, y)
        end: Ending point (x, y)
        control1: First control point (optional, auto-generated if None)
        control2: Second control point (optional, auto-generated if None)
        steps: Number of points to generate
    
    Returns:
        List of (x, y) points along the curve
    """
    if control1 is None:
        # Generate random control point
        control1 = (
            start[0] + (end[0] - start[0]) * 0.3 + random.uniform(-50, 50),
            start[1] + (end[1] - start[1]) * 0.1 + random.uniform(-50, 50)
        )
    
    if control2 is None:
        control2 = (
            start[0] + (end[0] - start[0]) * 0.7 + random.uniform(-50, 50),
            start[1] + (end[1] - start[1]) * 0.9 + random.uniform(-50, 50)
        )
    
    points = []
    for i in range(steps + 1):
        t = i / steps
        
        # Cubic Bezier formula
        x = (
            (1 - t) ** 3 * start[0] +
            3 * (1 - t) ** 2 * t * control1[0] +
            3 * (1 - t) * t ** 2 * control2[0] +
            t ** 3 * end[0]
        )
        y = (
            (1 - t) ** 3 * start[1] +
            3 * (1 - t) ** 2 * t * control1[1] +
            3 * (1 - t) * t ** 2 * control2[1] +
            t ** 3 * end[1]
        )
        
        points.append((int(x), int(y)))
    
    return points


async def human_like_mouse_move(page: Page, x: int, y: int) -> None:
    """
    Move mouse to target position with human-like movement.
    
    Args:
        page: Playwright page
        x: Target X coordinate
        y: Target Y coordinate
    """
    # Get current mouse position (or use a random starting point)
    try:
        current_pos = await page.evaluate("() => ({x: window.mouseX || 0, y: window.mouseY || 0})")
        start = (current_pos.get('x', 0), current_pos.get('y', 0))
    except:
        start = (random.randint(0, 100), random.randint(0, 100))
    
    end = (x, y)
    
    # Generate Bezier curve path
    points = bezier_curve(start, end, steps=random.randint(20, 40))
    
    # Move along the path with variable speed
    for i, point in enumerate(points):
        delay = random.uniform(1, 5)  # Variable delay between movements
        await page.mouse.move(point[0], point[1])
        await page.wait_for_timeout(delay)


def human_like_type_delay() -> int:
    """
    Generate a human-like delay between keystrokes.
    
    Returns:
        Delay in milliseconds
    """
    # Most keystrokes are fast, occasional pauses
    if random.random() < 0.1:
        # Occasional hesitation
        return random.randint(200, 500)
    elif random.random() < 0.2:
        # Slightly slower
        return random.randint(100, 200)
    else:
        # Normal typing speed
        return random.randint(30, 100)


def random_delay(min_ms: int = 100, max_ms: int = 500) -> int:
    """
    Generate a random delay for more human-like behavior.
    
    Args:
        min_ms: Minimum delay in milliseconds
        max_ms: Maximum delay in milliseconds
    
    Returns:
        Random delay in milliseconds
    """
    return random.randint(min_ms, max_ms)
