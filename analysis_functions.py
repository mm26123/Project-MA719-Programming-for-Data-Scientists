"""Functions for Penguin body-mass analysis."""

def calculate_mean(values):
    if len(values) == 0:
        raise ValueError("Cannot calculate the mean of an empty sequence.")
    return sum(values) / len(values)
    """Return mean of a non-empty sequence of numbers.
    Raises:
        ValueError: If values is empty.
    """
    
def calculate_difference(first_value, second_value):
    """Return difference between two values."""
    return first_value - second_value

def calculate_species_average(data):
    """Calculate average body mass for each species."""
    return data.groupby("species")["body_mass_g"].mean()

def compare_sex_average(data):
    """Compare average body mass between male and female penguins."""
    return data.groupby("sex")["body_mass_g"].mean()

def find_heaviest_species(data):
    """Return species with highest average body mass."""
    averages = calculate_species_average(data)
    return averages.idxmax()
