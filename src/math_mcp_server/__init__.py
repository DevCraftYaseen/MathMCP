from fastmcp import FastMCP

# Create the FastMCP server instance
mcp = FastMCP("Math Operations Server")

@mcp.tool()
def add(a: float, b: float) -> str:
    """Add two numbers together.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        The sum of a and b
    """
    result = a + b
    return f"{a} + {b} = {result}"


@mcp.tool()
def subtract(a: float, b: float) -> str:
    """Subtract second number from first number.
    
    Args:
        a: First number (minuend)
        b: Second number (subtrahend)
    
    Returns:
        The difference of a and b
    """
    result = a - b
    return f"{a} - {b} = {result}"


@mcp.tool()
def multiply(a: float, b: float) -> str:
    """Multiply two numbers together.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        The product of a and b
    """
    result = a * b
    return f"{a} × {b} = {result}"


@mcp.tool()
def divide(a: float, b: float) -> str:
    """Divide first number by second number.
    
    Args:
        a: Numerator
        b: Denominator (cannot be zero)
    
    Returns:
        The quotient of a divided by b
    
    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    
    result = a / b
    return f"{a} ÷ {b} = {result}"


@mcp.tool()
def modulus(a: float, b: float) -> str:
    """Calculate the remainder when first number is divided by second number.
    
    Args:
        a: Dividend
        b: Divisor (cannot be zero)
    
    Returns:
        The remainder of a divided by b
    
    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot perform modulus with zero divisor")
    
    result = a % b
    return f"{a} % {b} = {result}"

if __name__ == "__main__":
    mcp.run()