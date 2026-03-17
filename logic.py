from datetime import datetime

def validate_expense(category, amount_str):
    """
    Validates expense input.
    Returns (True, amount) if valid, (False, 0) otherwise.
    """
    try:
        # Remove currency symbols and whitespace before conversion
        amount = float(amount_str.replace('$', '').strip())
        if category and amount > 0:
            return True, amount
    except ValueError:
        pass
    return False, 0

def get_current_date():
    """Returns the current date in YYYY-MM-DD format."""
    return datetime.now().strftime("%Y-%m-%d")

def format_desc(description):
    """Truncates the description for the list view to maintain UI consistency."""
    return (description[:15] + '...') if len(description) > 15 else description