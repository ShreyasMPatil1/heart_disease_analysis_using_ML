# IMPORTANT: Ensure all image/icon paths below exist and are valid image files.
# If any file is missing or corrupted, GUI modules may crash silently.
# Theme definitions for light and dark mode

import os

logo_path = '../gui/heart_logo.jpeg'  # Use the new JPEG logo file
icon_path = '../gui/heart_logo.jpeg'  # Use the same logo as icon for now

themes = {
    'light': {
        'header_bg': '#e3f0fa',         # Soft hospital blue
        'main_bg': '#f8fbfd',           # Very light blue/white
        'accent': '#2196f3',            # Hospital blue (primary accent)
        'text_fg': '#222b38',           # Dark gray for text
        'button_bg': '#2196f3',         # Blue buttons
        'button_fg': '#ffffff',         # White text on buttons
        'button_hover': '#1565c0',      # Darker blue on hover
        'entry_bg': '#f0f4f8',          # Light blue/gray for entry fields
        'entry_fg': '#222b38',
        'desc_fg': '#6c7a89',           # Muted gray for descriptions
        'danger': '#e74c3c',            # Red for errors
        'success': '#43a047',           # Green for success
        'warning': '#fbc02d',           # Yellow for warnings
        'info': '#00bcd4',              # Teal for info
        'muted': '#b0bec5',             # Light gray for muted elements
        'logo': logo_path,
        'icon': icon_path,
        'back_btn_bg': '#b0bec5',
        'back_btn_hover': '#90a4ae',
        'card_bg': '#ffffff',           # White for cards
        'card_border': '#e2e8f0',       # Light border for cards
        'primary': '#2c3e50',           # Dark blue-gray
        'secondary': '#34495e',         # Slightly lighter blue-gray
        'light': '#ecf0f1',             # Light gray
        'white': '#ffffff',
        'text_dark': '#2c3e50',
        'text_light': '#7f8c8d',
    },
    'dark': {
        'header_bg': '#1a2636',
        'main_bg': '#222b38',
        'accent': '#2196f3',
        'text_fg': '#f8fbfd',
        'button_bg': '#2196f3',
        'button_fg': '#ffffff',
        'button_hover': '#1565c0',
        'entry_bg': '#2c3e50',
        'entry_fg': '#f8fbfd',
        'desc_fg': '#b0bec5',
        'danger': '#e74c3c',
        'success': '#43a047',
        'warning': '#fbc02d',
        'info': '#00bcd4',
        'muted': '#6c7a89',
        'logo': logo_path,
        'icon': icon_path,
        'back_btn_bg': '#6c7a89',
        'back_btn_hover': '#4b5a6a',
        'card_bg': '#2c3e50',           # Dark for cards
        'card_border': '#34495e',       # Dark border for cards
        'primary': '#1a2636',
        'secondary': '#2c3e50',
        'light': '#34495e',
        'white': '#2c3e50',
        'text_dark': '#f8fbfd',
        'text_light': '#b0bec5',
    }
}

class ThemeManager:
    """Centralized theme manager to ensure consistent theming across all GUI modules"""
    
    def __init__(self):
        self._current_theme = 'light'
        self._theme_data = themes[self._current_theme].copy()
    
    def get_theme(self):
        """Get current theme data"""
        return self._theme_data.copy()
    
    def set_theme(self, theme_name):
        """Set theme by name"""
        if theme_name in themes:
            self._current_theme = theme_name
            self._theme_data = themes[theme_name].copy()
            return True
        return False
    
    def get_current_theme_name(self):
        """Get current theme name"""
        return self._current_theme
    
    def toggle_theme(self):
        """Toggle between light and dark themes"""
        new_theme = 'dark' if self._current_theme == 'light' else 'light'
        return self.set_theme(new_theme)
    
    def get_color(self, color_name):
        """Get specific color from current theme"""
        return self._theme_data.get(color_name, '#000000')

# Global theme manager instance
_theme_manager = ThemeManager()

# Backward compatibility functions
def get_theme():
    """Get current theme data (backward compatibility)"""
    return _theme_manager.get_theme()

def set_theme(theme_name):
    """Set theme by name (backward compatibility)"""
    return _theme_manager.set_theme(theme_name)

def get_current_theme():
    """Get current theme name (backward compatibility)"""
    return _theme_manager.get_current_theme_name()

# Initialize with light theme
current_theme = 'light' 