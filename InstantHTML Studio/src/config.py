"""
Configuration module for HTML Quick-Styler
Handles environment variables and application settings
"""

import os
from dotenv import load_dotenv
from typing import Optional

load_dotenv()


class Config:
    """Application configuration"""
    
    # API Configuration
    GRANITE_API_URL: Optional[str] = os.getenv(
        "GRANITE_API_URL",
        ""
    )
    GRANITE_API_KEY: Optional[str] = os.getenv(
        "GRANITE_API_KEY",
        ""
    )
    GRANITE_MODEL: str = "ibm/granite-3.3-2b-instruct"
    
    # Application Settings
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    PORT: int = int(os.getenv("PORT", "7860"))
    SHARE: bool = os.getenv("SHARE", "False").lower() == "true"
    
    # Page Types
    PAGE_TYPES: list = [
        "general",
        "landing",
        "portfolio",
        "blog",
        "dashboard"
    ]
    
    # CSS Configuration
    CSS_VARIABLES: dict = {
        "primary": "#3b82f6",
        "secondary": "#1f2937",
        "accent": "#f59e0b",
        "light": "#f9fafb",
        "text": "#111827",
        "transition": "all 0.3s ease"
    }
    
    # Responsive Breakpoints
    BREAKPOINTS: dict = {
        "sm": 480,
        "md": 768,
        "lg": 1200
    }
    
    # Output Settings
    OUTPUT_DIR: str = "output"
    MAX_FILENAME_LENGTH: int = 255
    ALLOWED_FILE_CHARS: str = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-"
    
    # Generation Settings
    API_TIMEOUT: int = 30
    MAX_TOKENS: int = 4096
    TEMPERATURE: float = 0.7
    
    @classmethod
    def is_api_configured(cls) -> bool:
        """Check if API credentials are configured"""
        return bool(cls.GRANITE_API_URL and cls.GRANITE_API_KEY)
    
    @classmethod
    def get_fallback_enabled(cls) -> bool:
        """Check if fallback templates should be used"""
        return not cls.is_api_configured()


# Default templates configuration
DEFAULT_TEMPLATES: dict = {
    "general": {
        "name": "General",
        "description": "Basic page structure",
        "icon": "📄"
    },
    "landing": {
        "name": "Landing Page",
        "description": "Hero section with features and CTA",
        "icon": "🎯"
    },
    "portfolio": {
        "name": "Portfolio",
        "description": "Showcase projects with grid layout",
        "icon": "🎨"
    },
    "blog": {
        "name": "Blog",
        "description": "Article-focused with clean typography",
        "icon": "📝"
    },
    "dashboard": {
        "name": "Dashboard",
        "description": "Admin/analytics dashboard layout",
        "icon": "📊"
    }
}


if __name__ == "__main__":
    # Print current configuration
    print("HTML Quick-Styler Configuration")
    print("=" * 50)
    print(f"Debug Mode: {Config.DEBUG}")
    print(f"Port: {Config.PORT}")
    print(f"Share: {Config.SHARE}")
    print(f"API Configured: {Config.is_api_configured()}")
    print(f"Using Fallback: {Config.get_fallback_enabled()}")
    print(f"Output Directory: {Config.OUTPUT_DIR}")
    print(f"Page Types: {', '.join(Config.PAGE_TYPES)}")
