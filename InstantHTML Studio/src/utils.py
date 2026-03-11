"""
Utility functions for HTML Quick-Styler
"""

import os
import re
from typing import Tuple
from datetime import datetime


def sanitize_filename(filename: str, max_length: int = 255) -> str:
    """
    Sanitize filename to be filesystem-safe
    
    Args:
        filename: Original filename
        max_length: Maximum filename length
        
    Returns:
        Sanitized filename
    """
    # Remove invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    
    # Replace spaces with underscores
    filename = filename.replace(' ', '_')
    
    # Remove consecutive underscores
    filename = re.sub(r'_+', '_', filename)
    
    # Truncate if too long
    if len(filename) > max_length:
        filename = filename[:max_length]
    
    # Ensure filename is not empty
    if not filename:
        filename = f"page_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    return filename


def create_complete_html(html: str, css: str, js: str = "") -> str:
    """
    Combine HTML, CSS, and JavaScript into a complete document
    
    Args:
        html: HTML content
        css: CSS content
        js: JavaScript content (optional)
        
    Returns:
        Complete HTML document with embedded CSS and JS
    """
    
    # Inject CSS into HTML
    if css:
        css_tag = f"\n    <style>\n        {css}\n    </style>"
        html = html.replace("</head>", f"{css_tag}\n</head>")
    
    # Inject JavaScript into HTML
    if js:
        js_tag = f"\n    <script>\n        {js}\n    </script>"
        html = html.replace("</body>", f"{js_tag}\n</body>")
    
    return html


def save_html_file(html: str, css: str, js: str, filename: str, output_dir: str = "output") -> Tuple[bool, str]:
    """
    Save HTML file with embedded CSS and JavaScript
    
    Args:
        html: HTML content
        css: CSS content
        js: JavaScript content
        filename: Filename to save as
        output_dir: Output directory
        
    Returns:
        Tuple of (success: bool, message: str)
    """
    
    if not html:
        return False, "No HTML content to save"
    
    try:
        # Sanitize filename
        filename = sanitize_filename(filename)
        if not filename.endswith('.html'):
            filename += '.html'
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Create complete HTML document
        complete_html = create_complete_html(html, css, js)
        
        # Save to file
        filepath = os.path.join(output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(complete_html)
        
        return True, f"File saved successfully: {filepath}"
        
    except Exception as e:
        return False, f"Error saving file: {str(e)}"


def validate_html(html: str) -> Tuple[bool, str]:
    """
    Basic HTML validation
    
    Args:
        html: HTML content to validate
        
    Returns:
        Tuple of (is_valid: bool, message: str)
    """
    
    if not html:
        return False, "HTML content is empty"
    
    # Check for basic HTML structure
    if "<!DOCTYPE" not in html and "<html" not in html:
        return True, "Warning: HTML lacks DOCTYPE or <html> tag"
    
    if "<head>" not in html:
        return True, "Warning: HTML lacks <head> tag"
    
    if "<body>" not in html:
        return True, "Warning: HTML lacks <body> tag"
    
    # Check for matching tags
    open_tags = len(re.findall(r'<([a-z]+)(?:\s|>)', html))
    close_tags = len(re.findall(r'</([a-z]+)>', html))
    
    if open_tags != close_tags:
        return True, f"Warning: Mismatched tags (open: {open_tags}, close: {close_tags})"
    
    return True, "HTML appears valid"


def validate_css(css: str) -> Tuple[bool, str]:
    """
    Basic CSS validation
    
    Args:
        css: CSS content to validate
        
    Returns:
        Tuple of (is_valid: bool, message: str)
    """
    
    if not css:
        return False, "CSS content is empty"
    
    # Check for unclosed braces
    open_braces = css.count('{')
    close_braces = css.count('}')
    
    if open_braces != close_braces:
        return True, f"Warning: Mismatched braces (open: {open_braces}, close: {close_braces})"
    
    # Check for common issues
    if '*{' in css and 'box-sizing' not in css:
        return True, "Tip: Consider setting box-sizing in * selector"
    
    return True, "CSS appears valid"


def get_file_size(filepath: str) -> str:
    """
    Get human-readable file size
    
    Args:
        filepath: Path to file
        
    Returns:
        Human-readable size string
    """
    
    size = os.path.getsize(filepath)
    
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024:
            return f"{size:.1f}{unit}"
        size /= 1024
    
    return f"{size:.1f}TB"


def extract_page_info(html: str) -> dict:
    """
    Extract metadata from generated HTML
    
    Args:
        html: HTML content
        
    Returns:
        Dictionary with page information
    """
    
    info = {
        "has_title": "<title>" in html,
        "has_meta_viewport": "viewport" in html,
        "has_lang": 'lang=' in html,
        "has_charset": "charset" in html,
        "line_count": len(html.split('\n')),
        "char_count": len(html),
    }
    
    # Extract title
    title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
    info["title"] = title_match.group(1) if title_match else "No title"
    
    # Count elements
    info["elements"] = {
        "h1": len(re.findall(r'<h1', html, re.IGNORECASE)),
        "h2": len(re.findall(r'<h2', html, re.IGNORECASE)),
        "buttons": len(re.findall(r'<button', html, re.IGNORECASE)),
        "links": len(re.findall(r'<a\s', html, re.IGNORECASE)),
        "images": len(re.findall(r'<img', html, re.IGNORECASE)),
    }
    
    return info


if __name__ == "__main__":
    # Test utilities
    print("Testing Utility Functions")
    print("=" * 50)
    
    # Test filename sanitization
    test_filename = "My Amazing Page!@#.html"
    sanitized = sanitize_filename(test_filename)
    print(f"Sanitized: {test_filename} -> {sanitized}")
