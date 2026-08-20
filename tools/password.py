from langchain.tools import tool
import random
import string


@tool
def generate_password(length: int = 12, include_numbers: bool = True, include_symbols: bool = True) -> str:
    """
    Generate a strong random password for the user.
    
    Use this tool when the user says things like:
    - "Generate a password"
    - "Create a password"
    - "Strong password"
    - "Random password"
    - "Password generator"
    - "I need a password"
    - "Secure password"
    
    Parameters:
        length (int): How many characters the password should have. 
                      Default is 12. User might say "8 characters" or "16 characters".
        include_numbers (bool): Whether to include numbers (0-9). 
                                Default is True. User might say "no numbers" or "letters only".
        include_symbols (bool): Whether to include special characters (!@#$%^&*).
                                Default is True. User might say "no symbols" or "simple password".
    
    Returns:
        str: A generated password with details about its settings.
    """
    
    # Start with letters (a-z, A-Z)
    characters = string.ascii_letters
    
    # Add numbers if requested (0-9)
    if include_numbers:
        characters += string.digits
    
    # Add symbols if requested (!@#$%^&* etc.)
    if include_symbols:
        characters += string.punctuation
    
    # Generate the password by picking random characters
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return (
        f"🔐 Generated Password: `{password}`\n\n"
        f"Length: {length} | "
        f"Numbers: {'Yes' if include_numbers else 'No'} | "
        f"Symbols: {'Yes' if include_symbols else 'No'}"
    )