# Helper functions for the application

def sanitize_input(text):
    """Sanitize user input"""
    return text.strip() if text else ""

def format_response(text, max_length=150):
    """Format response text to reasonable length"""
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text
