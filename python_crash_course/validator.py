import re

def validate_email(email):
    """Validate an email address using a regular expression."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if re.match(pattern, email):
        return True
    else:
        return False