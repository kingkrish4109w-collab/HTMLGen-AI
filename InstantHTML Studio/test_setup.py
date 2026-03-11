"""
Test script to verify HTML Quick-Styler installation and functionality
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        from config import Config
        print("✓ config module imported")
        
        from html_generator import HTMLGenerator, GeneratedPage
        print("✓ html_generator module imported")
        
        from utils import sanitize_filename, validate_html
        print("✓ utils module imported")
        
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False


def test_html_generation():
    """Test HTML generation functionality"""
    print("\nTesting HTML generation...")
    try:
        from html_generator import HTMLGenerator
        
        generator = HTMLGenerator()
        
        # Test landing page generation
        result = generator.generate(
            "Create a professional landing page",
            page_type="landing"
        )
        
        if result.html and result.css:
            print("✓ Generated landing page HTML")
            print(f"  - HTML length: {len(result.html)} characters")
            print(f"  - CSS length: {len(result.css)} characters")
            
            if result.metadata:
                print(f"  - Page type: {result.metadata.get('type', 'unknown')}")
                features = result.metadata.get('features', [])
                if features:
                    print(f"  - Features: {', '.join(features[:3])}")
            
            return True
        else:
            print("✗ Generated HTML is empty")
            return False
            
    except Exception as e:
        print(f"✗ Generation failed: {e}")
        return False


def test_file_operations():
    """Test file save/load operations"""
    print("\nTesting file operations...")
    try:
        from utils import sanitize_filename, save_html_file
        
        # Test filename sanitization
        test_names = [
            "My Amazing Page!@#.html",
            "page with spaces",
            "invalid/chars:in*name"
        ]
        
        for name in test_names:
            sanitized = sanitize_filename(name)
            print(f"✓ Sanitized '{name}' -> '{sanitized}'")
        
        # Test file saving
        success, message = save_html_file(
            "<html><body>Test</body></html>",
            "body { color: blue; }",
            "",
            "test_page",
            "output"
        )
        
        if success:
            print("✓ File saved successfully")
            return True
        else:
            print(f"✗ File save failed: {message}")
            return False
            
    except Exception as e:
        print(f"✗ File operations failed: {e}")
        return False


def test_config():
    """Test configuration"""
    print("\nTesting configuration...")
    try:
        from config import Config, DEFAULT_TEMPLATES
        
        print(f"✓ Debug mode: {Config.DEBUG}")
        print(f"✓ Port: {Config.PORT}")
        print(f"✓ API configured: {Config.is_api_configured()}")
        print(f"✓ Page types: {', '.join(Config.PAGE_TYPES)}")
        print(f"✓ Default templates: {len(DEFAULT_TEMPLATES)} available")
        
        return True
        
    except Exception as e:
        print(f"✗ Config test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("HTML Quick-Styler - System Test")
    print("=" * 60)
    
    tests = [
        ("Imports", test_imports),
        ("HTML Generation", test_html_generation),
        ("File Operations", test_file_operations),
        ("Configuration", test_config),
    ]
    
    results = {}
    for test_name, test_func in tests:
        results[test_name] = test_func()
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All systems operational! Ready to generate HTML pages.")
        return 0
    else:
        print(f"\n✗ {total - passed} test(s) failed. Check the output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
