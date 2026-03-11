#!/usr/bin/env python
"""
HTML Quick-Styler Demo Script
Shows how to use the HTML generator programmatically
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from html_generator import HTMLGenerator
from utils import save_html_file, extract_page_info


def demo_landing_page():
    """Generate and save a landing page"""
    print("=" * 60)
    print("HTML Quick-Styler Demo - Landing Page")
    print("=" * 60)
    
    generator = HTMLGenerator()
    
    # Generate landing page
    result = generator.generate(
        user_requirement="Create a modern landing page for an AI startup",
        page_type="landing"
    )
    
    # Get page info
    info = extract_page_info(result.html)
    
    print(f"\n✓ Generated: {info['title']}")
    print(f"  - HTML: {info['char_count']:,} characters")
    print(f"  - CSS: {len(result.css):,} characters")
    print(f"  - H1 tags: {info['elements']['h1']}")
    print(f"  - Buttons: {info['elements']['buttons']}")
    print(f"  - Links: {info['elements']['links']}")
    
    # Save to file
    success, message = save_html_file(
        result.html,
        result.css,
        result.javascript,
        "demo_landing_page",
        "output"
    )
    
    print(f"\n{message}")
    return result


def demo_portfolio():
    """Generate and save a portfolio page"""
    print("\n" + "=" * 60)
    print("HTML Quick-Styler Demo - Portfolio Page")
    print("=" * 60)
    
    generator = HTMLGenerator()
    
    # Generate portfolio page
    result = generator.generate(
        user_requirement="Create a professional portfolio for a designer",
        page_type="portfolio"
    )
    
    # Get page info
    info = extract_page_info(result.html)
    
    print(f"\n✓ Generated: {info['title']}")
    print(f"  - HTML: {info['char_count']:,} characters")
    print(f"  - CSS: {len(result.css):,} characters")
    print(f"  - Images: {info['elements']['images']}")
    print(f"  - Links: {info['elements']['links']}")
    
    # Save to file
    success, message = save_html_file(
        result.html,
        result.css,
        result.javascript,
        "demo_portfolio",
        "output"
    )
    
    print(f"\n{message}")
    return result


def demo_blog():
    """Generate and save a blog page"""
    print("\n" + "=" * 60)
    print("HTML Quick-Styler Demo - Blog Homepage")
    print("=" * 60)
    
    generator = HTMLGenerator()
    
    # Generate blog page
    result = generator.generate(
        user_requirement="Create a blog homepage with recent articles",
        page_type="blog"
    )
    
    # Get page info
    info = extract_page_info(result.html)
    
    print(f"\n✓ Generated: {info['title']}")
    print(f"  - HTML: {info['char_count']:,} characters")
    print(f"  - CSS: {len(result.css):,} characters")
    print(f"  - H2 tags: {info['elements']['h2']}")
    print(f"  - Links: {info['elements']['links']}")
    
    # Save to file
    success, message = save_html_file(
        result.html,
        result.css,
        result.javascript,
        "demo_blog",
        "output"
    )
    
    print(f"\n{message}")
    return result


def demo_dashboard():
    """Generate and save a dashboard"""
    print("\n" + "=" * 60)
    print("HTML Quick-Styler Demo - Admin Dashboard")
    print("=" * 60)
    
    generator = HTMLGenerator()
    
    # Generate dashboard
    result = generator.generate(
        user_requirement="Create a dashboard layout for analytics",
        page_type="dashboard"
    )
    
    # Get page info
    info = extract_page_info(result.html)
    
    print(f"\n✓ Generated: {info['title']}")
    print(f"  - HTML: {info['char_count']:,} characters")
    print(f"  - CSS: {len(result.css):,} characters")
    print(f"  - Total elements: {sum(info['elements'].values())}")
    
    # Save to file
    success, message = save_html_file(
        result.html,
        result.css,
        result.javascript,
        "demo_dashboard",
        "output"
    )
    
    print(f"\n{message}")
    return result


def show_css_preview(result):
    """Show a snippet of the CSS"""
    print("\n📋 CSS Preview (first 300 characters):")
    print("─" * 60)
    print(result.css[:300] + "...")
    print("─" * 60)


def main():
    """Run demos"""
    print("\n🎨 HTML Quick-Styler - Demonstration\n")
    
    try:
        # Generate landing page
        landing_result = demo_landing_page()
        show_css_preview(landing_result)
        
        # Generate portfolio
        portfolio_result = demo_portfolio()
        show_css_preview(portfolio_result)
        
        # Generate blog
        blog_result = demo_blog()
        show_css_preview(blog_result)
        
        # Generate dashboard
        dashboard_result = demo_dashboard()
        show_css_preview(dashboard_result)
        
        # Summary
        print("\n" + "=" * 60)
        print("Demo Complete! ✓")
        print("=" * 60)
        print("\n📁 Generated files saved to: output/")
        print("\nFiles created:")
        print("  - demo_landing_page.html")
        print("  - demo_portfolio.html")
        print("  - demo_blog.html")
        print("  - demo_dashboard.html")
        print("\n🌐 Open these files in a web browser to preview")
        print("\n💡 Tip: You can now:")
        print("  1. Edit the HTML/CSS to customize")
        print("  2. Deploy to a web server")
        print("  3. Use as templates for your own projects")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
