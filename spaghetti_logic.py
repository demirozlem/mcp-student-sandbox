"""
Clean Code refactoring: Separated concerns for calculation, logging, and printing.
Each function has a single, well-defined responsibility.
"""

# Constants
PRICE_MULTIPLIER = 1.15  # 15% tax/markup
LOG_FILE_PATH = "log.txt"


def calculate_values(data: list) -> list:
    """
    Apply price multiplier to each item.
    
    Args:
        data: List of numeric values to process
        
    Returns:
        List of calculated values (price * PRICE_MULTIPLIER)
    """
    processed_values = []
    for item in data:
        calculated_value = item * PRICE_MULTIPLIER
        processed_values.append(calculated_value)
    return processed_values


def format_output(processed_values: list) -> list:
    """
    Format values as human-readable strings.
    
    Args:
        processed_values: List of numeric values
        
    Returns:
        List of formatted strings with 2 decimal places
    """
    formatted_messages = []
    for value in processed_values:
        formatted_message = f"Total: {value:.2f}"
        formatted_messages.append(formatted_message)
    return formatted_messages


def log_results(processed_values: list, file_path: str = LOG_FILE_PATH) -> None:
    """
    Write results to a log file.
    
    Args:
        processed_values: List of calculated values
        file_path: Path to the log file (default: "log.txt")
    """
    try:
        with open(file_path, "a") as log_file:
            log_file.write(str(processed_values) + "\n")
    except IOError as error:
        print(f"Error writing to log file {file_path}: {error}")


def display_results(formatted_messages: list) -> None:
    """
    Print formatted results to console.
    
    Args:
        formatted_messages: List of formatted output strings
    """
    for message in formatted_messages:
        print(message)


def process_data(data: list, enable_logging: bool = True, enable_display: bool = True) -> list:
    """
    Process data through calculation, formatting, and optional logging/display.
    
    This orchestrator function handles the workflow while delegating
    specific responsibilities to individual functions.
    
    Args:
        data: List of numeric values to process
        enable_logging: Whether to write results to log file (default: True)
        enable_display: Whether to print results to console (default: True)
        
    Returns:
        List of processed values
    """
    # Step 1: Calculate values (Pure function - no side effects)
    processed_values = calculate_values(data)
    
    # Step 2: Log results (Side effect)
    if enable_logging:
        log_results(processed_values)
    
    # Step 3: Format and display (Side effects)
    if enable_display:
        formatted_messages = format_output(processed_values)
        display_results(formatted_messages)
    
    return processed_values