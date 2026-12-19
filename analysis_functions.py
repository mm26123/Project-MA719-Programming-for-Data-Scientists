"""Functions for Penguin body-mass analysis."""

def calculate_mean(values):
    if len(values) == 0:
        raise ValueError("Cannot calculate the mean of an empty sequence.")
    return sum(values) / len(values)

    """Return arithmetic mean of a non-empty sequence of numbers.
    Raises:
        ValueError: If values is empty.
    """
  
def calculate_difference(first_value, second_value):
    """Return the difference between two values (first minus second)."""
    return first_value - second_value
