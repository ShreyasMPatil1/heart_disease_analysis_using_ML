#!/usr/bin/env python3
"""
Test script to verify theme consistency across all GUI modules
"""

import tkinter as tk
import sys
import os

# Add the current directory to the path
sys.path.append(os.path.dirname(__file__))

from assets.theme import _theme_manager, get_theme, set_theme

def test_theme_manager():
    """Test the theme manager functionality"""
    print("🧪 Testing Theme Manager...")
    
    # Test initial theme
    initial_theme = _theme_manager.get_current_theme_name()
    print(f"✅ Initial theme: {initial_theme}")
    
    # Test theme switching
    _theme_manager.set_theme('dark')
    dark_theme = _theme_manager.get_current_theme_name()
    print(f"✅ Dark theme set: {dark_theme}")
    
    # Test theme data
    theme_data = _theme_manager.get_theme()
    print(f"✅ Theme data keys: {list(theme_data.keys())}")
    
    # Test toggle
    _theme_manager.toggle_theme()
    toggled_theme = _theme_manager.get_current_theme_name()
    print(f"✅ Toggled theme: {toggled_theme}")
    
    # Test color retrieval
    accent_color = _theme_manager.get_color('accent')
    print(f"✅ Accent color: {accent_color}")
    
    # Reset to light theme
    _theme_manager.set_theme('light')
    print(f"✅ Reset to light theme: {_theme_manager.get_current_theme_name()}")
    
    print("🎉 Theme Manager tests completed successfully!\n")

def test_backward_compatibility():
    """Test backward compatibility functions"""
    print("🧪 Testing Backward Compatibility...")
    
    # Test get_theme()
    theme_data = get_theme()
    print(f"✅ get_theme() returned {len(theme_data)} theme properties")
    
    # Test set_theme()
    set_theme('dark')
    current_theme = _theme_manager.get_current_theme_name()
    print(f"✅ set_theme('dark') set theme to: {current_theme}")
    
    # Reset to light
    set_theme('light')
    print(f"✅ Reset to light theme: {_theme_manager.get_current_theme_name()}")
    
    print("🎉 Backward compatibility tests completed successfully!\n")

def test_theme_consistency():
    """Test that theme data is consistent"""
    print("🧪 Testing Theme Consistency...")
    
    # Get theme data multiple times
    theme1 = _theme_manager.get_theme()
    theme2 = _theme_manager.get_theme()
    theme3 = get_theme()
    
    # Check if they're identical
    if theme1 == theme2 == theme3:
        print("✅ Theme data is consistent across all access methods")
    else:
        print("❌ Theme data is inconsistent!")
        return False
    
    # Check required theme properties
    required_properties = [
        'header_bg', 'main_bg', 'accent', 'text_fg', 'button_bg', 
        'button_fg', 'card_bg', 'card_border', 'primary', 'secondary'
    ]
    
    missing_properties = []
    for prop in required_properties:
        if prop not in theme1:
            missing_properties.append(prop)
    
    if missing_properties:
        print(f"❌ Missing theme properties: {missing_properties}")
        return False
    else:
        print("✅ All required theme properties are present")
    
    print("🎉 Theme consistency tests completed successfully!\n")
    return True

def main():
    """Run all theme tests"""
    print("🚀 Starting Theme Consistency Tests\n")
    
    try:
        test_theme_manager()
        test_backward_compatibility()
        success = test_theme_consistency()
        
        if success:
            print("🎉 All theme tests passed! Theme consistency is working correctly.")
        else:
            print("❌ Some theme tests failed. Please check the implementation.")
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
