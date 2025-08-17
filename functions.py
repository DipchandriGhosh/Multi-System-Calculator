# functions.py

# Conversion functions
def convert_number(number: str, from_base: str, to_base: str) -> str:
    """Convert number between binary, decimal, octal, and hex."""
    bases = {
        "Binary": 2,
        "Decimal": 10,
        "Octal": 8,
        "Hexadecimal": 16,
    }

    try:
        # Convert input number to decimal first
        decimal_value = int(number, bases[from_base])

        # Convert decimal to target base
        if to_base == "Binary":
            return bin(decimal_value)[2:]
        elif to_base == "Decimal":
            return str(decimal_value)
        elif to_base == "Octal":
            return oct(decimal_value)[2:]
        elif to_base == "Hexadecimal":
            return hex(decimal_value)[2:].upper()
    except ValueError:
        return "Invalid number for the chosen base."


# Arithmetic operations in number systems
def calculate_numbers(num1: str, num2: str, base: str, operation: str) -> str:
    """Perform arithmetic operations on two numbers in the same base."""
    bases = {
        "Binary": 2,
        "Decimal": 10,
        "Octal": 8,
        "Hexadecimal": 16,
    }

    try:
        # Convert inputs to decimal
        n1 = int(num1, bases[base])
        n2 = int(num2, bases[base])

        # Perform operation
        if operation == "Addition":
            result = n1 + n2
        elif operation == "Subtraction":
            result = n1 - n2
        elif operation == "Multiplication":
            result = n1 * n2
        elif operation == "Division":
            if n2 == 0:
                return "Error: Division by zero"
            result = n1 // n2  # integer division
        else:
            return "Invalid operation"

        # Convert result back to same base
        if base == "Binary":
            return bin(result)[2:]
        elif base == "Decimal":
            return str(result)
        elif base == "Octal":
            return oct(result)[2:]
        elif base == "Hexadecimal":
            return hex(result)[2:].upper()
    except ValueError:
        return "Invalid input number."
