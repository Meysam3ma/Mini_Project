def check_value(x):
    """Check if the value equals 4 and return it if so."""
    if x == 4:
        return x
    return None


if __name__ == "__main__":
    x = 4
    result = check_value(x)
    if result is not None:
        print(result)