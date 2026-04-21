import numpy as np
from PIL import Image
import os


def ft_load(path: str) -> np.array:
    """
    Loads an image from the specified path, prints its shape, 
    and returns its pixel content in RGB format.
    """
    try:
        # Check if path exists and is a file
        if not os.path.exists(path):
            raise FileNotFoundError(f"The file {path} does not exist.")
        
        # Open the image
        img = Image.open(path)
        
        # Ensure the image is in RGB format (3 channels)
        # Even if the source is JPG/JPEG, this guarantees the shape (x, y, 3)
        img_rgb = img.convert("RGB")
        
        # Convert to numpy array for manipulation and shape retrieval
        data = np.array(img_rgb)
        
        print(f"The shape of image is: {data.shape}")
        
        return data

    except Exception as e:
        # Provide a clear error message as required by the subject
        print(f"Error: {e}")
        return None


def main():
    """
    Internal tester to verify the loading logic.
    """
    # Replace with your actual image path for testing
    # print(ft_load("landscape.jpg"))
    pass


if __name__ == "__main__":
    main()