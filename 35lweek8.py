import re

def is_valid_email(email):
    """Validate email using regex pattern."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def get_validation_reason(email):
    """Return reason why email is valid or invalid."""
    if not email:
        return "Email is empty"
    
    if '@' not in email:
        return "Missing '@' symbol"
    
    parts = email.split('@')
    if len(parts) != 2:
        return "Multiple '@' symbols found"
    
    local, domain = parts
    
    if not local:
        return "Local part (before @) is empty"
    
    if not domain:
        return "Domain part (after @) is empty"
    
    if '.' not in domain:
        return "Domain missing '.' extension"
    
    if not re.match(r'^[a-zA-Z0-9._%+-]+$', local):
        return "Local part contains invalid characters"
    
    if not re.match(r'^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', domain):
        return "Domain format is invalid"
    
    return "Valid email"

def main():
    """Main function to handle user input loop."""
    print("Email Validator")
    print("Enter 'quit' to exit\n")
    
    while True:
        email = input("Enter an email address: ").strip()
        
        if email.lower() == 'quit':
            print("Goodbye!")
            break
        
        is_valid = is_valid_email(email)
        reason = get_validation_reason(email)
        
        status = "Valid" if is_valid else "Invalid"
        print(f"Status: {status}")
        print(f"Reason: {reason}\n")

if __name__ == "__main__":
    main()
