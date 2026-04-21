import numpy as np

def give_bmi(height: list[int | float], weight: list[int | float]) -> list[int | float]:
    """
    Calculates BMI values from height and weight lists.
    Formula: weight / (height * height)
    """
    if not isinstance(height, list) or not isinstance(weight, list):
        raise TypeError("Inputs must be lists.")
    if len(height) != len(weight):
        raise ValueError("Height and weight lists must be the same size.")
    
    # Using numpy for the calculation as allowed [cite: 54]
    np_height = np.array(height)
    np_weight = np.array(weight)
    
    if not np.issubdtype(np_height.dtype, np.number) or \
       not np.issubdtype(np_weight.dtype, np.number):
        raise TypeError("List elements must be integers or floats.")

    bmi_values = np_weight / (np_height ** 2)
    return bmi_values.tolist()

def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Returns a list of booleans indicating if BMI exceeds the limit.
    """
    if not isinstance(bmi, list):
        raise TypeError("BMI must be a list.")
    
    return [val > limit for val in bmi]

def main():
    # Example test from the subject [cite: 62]
    # height = [2.71, 1.15]
    # weight = [166.3, 38.4]
    # try:
    #     bmi = give_bmi(height, weight)
    #     print(bmi, type(bmi))
    #     print(apply_limit(bmi, 26))
    # except Exception as e:
    #     print(f"Error: {e}")
    pass

if __name__ == "__main__":
    main()