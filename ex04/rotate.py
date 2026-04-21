import numpy as np
from load_image import ft_load
import matplotlib.pyplot as plt


def manual_transpose(array):
    """
    Transposes a 2D array manually by swapping rows and columns.
    No library functions are used for the transpose operation.
    """
    # Get dimensions
    rows = len(array)
    cols = len(array[0])
    
    # Initialize a new list of lists with swapped dimensions (cols x rows)
    # This fulfills the 'no library' requirement for the transpose logic.
    transposed = [[0 for _ in range(rows)] for _ in range(cols)]
    
    for i in range(rows):
        for j in range(cols):
            transposed[j][i] = array[i][j]
            
    return np.array(transposed)


def main():
    """
    Loads animal.jpeg, slices it into a square, transposes it manually,
    and displays the result.
    """
    try:
        # Load the image using your ex02 function
        img = ft_load("animal.jpeg")
        if img is None:
            return

        # 1. Cut a square part (400x400) and pick one channel
        # The subject shows a shape of (400, 400, 1) or (400, 400)
        # We take a slice and reduce it to 2D for easier manual transpose
        square_part = img[100:500, 450:850, 0]
        
        print(f"The shape of image is: {square_part.shape}")
        print(np.expand_dims(square_part, axis=-1)) # Print as (400, 400, 1)

        # 2. Transpose it manually
        rotated_img = manual_transpose(square_part)
        
        # 3. Output results
        print(f"New shape after Transpose: {rotated_img.shape}")
        print(rotated_img)
        
        # 4. Display the image
        plt.imshow(rotated_img, cmap='gray')
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()