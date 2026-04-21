import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """
    Takes a 2D array, prints its shape, and returns a truncated version
    using the slicing method. Handles error cases for non-list inputs
    and inconsistent row sizes.
    """
    # Validation: Check if input is a list [cite: 84]
    if not isinstance(family, list):
        raise TypeError("Input 'family' must be a list.")

    # Validation: Check if all rows are the same size [cite: 84]
    if any(len(row) != len(family[0]) for row in family):
        raise ValueError("Input lists are not the same size.")

    try:
        # Convert to numpy array to easily retrieve the shape [cite: 81]
        np_family = np.array(family)
        print(f"My shape is : {np_family.shape}")

        # Use the slicing method as strictly required 
        # start:inclusive, end:exclusive
        truncated_array = np_family[start:end]

        print(f"My new shape is : {truncated_array.shape}")

        # Return as a list as per prototype [cite: 86]
        return truncated_array.tolist()

    except Exception as e:
        # Caught exceptions must not stop the evaluation abruptly [cite: 41]
        print(f"An error occurred: {e}")
        return []


def main():
    """
    Tester function to verify exercise requirements. [cite: 35]
    """
    # family = [[1.80, 78.4],
    #           [2.15, 102.7],
    #           [2.10, 98.5],
    #           [1.88, 75.2]]
    
    # try:
    #     print(slice_me(family, 0, 2))
    #     print(slice_me(family, 1, -2))
    # except Exception as e:
    #     print(f"Tester Error: {e}")
    pass


if __name__ == "__main__":
    main()