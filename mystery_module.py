"""
Quadratic Equation Solver Module

Solves quadratic equations of the form: ax² + bx + c = 0
Uses the quadratic formula with discriminant analysis.
"""

import math


def solve_quadratic_equation(a, b, c):
    """
    Solve a quadratic equation using the quadratic formula.
    
    Given: ax² + bx + c = 0
    
    Args:
        a (float): Coefficient of x² (must not be 0)
        b (float): Coefficient of x
        c (float): Constant term
    
    Returns:
        tuple: (root1, root2) - Two solution roots if discriminant >= 0
        None: If discriminant < 0 (no real solutions exist)
    
    Formula:
        x = (-b ± √discriminant) / (2a)
        where discriminant = b² - 4ac
    
    Example:
        >>> solve_quadratic_equation(1, -3, 2)  # x² - 3x + 2 = 0
        (2.0, 1.0)
    """
    # Calculate discriminant (determines nature of roots)
    discriminant = b**2 - 4 * a * c
    
    # If discriminant < 0, no real solutions exist
    if discriminant < 0:
        return None
    
    # Calculate two solutions using quadratic formula
    root1 = (-b + math.sqrt(discriminant)) / (2 * a)
    root2 = (-b - math.sqrt(discriminant)) / (2 * a)
    
    return (root1, root2)