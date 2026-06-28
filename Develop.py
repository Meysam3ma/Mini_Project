def check_value(x):
    """Check if the value equals 4 and return it if so.

    Args:
        x: The value to check.

    Returns:
        x if x == 4, otherwise None.
    """
    if x == 4:
        return x
    return None


def format_output(x):
    """Format the value for display if it equals 4.

    Args:
        x: The value to check and format.

    Returns:
        String representation of x if x == 4, otherwise empty string.
    """
    if x == 4:
        return str(x)
    return ""


if __name__ == '__main__':
    x = 4
    result = check_value(x)
    if result is not None:
        print(result)
