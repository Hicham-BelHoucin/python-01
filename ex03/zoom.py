import numpy as np
from load_image import ft_load
import matplotlib.pyplot as plt


def main():
    """
    Loads animal.jpeg, zooms into a 400x400 section, 
    converts to a single channel, and displays it.
    """
    try:
        # Load the initial image
        img = ft_load("animal.jpeg")
        if img is None:
            return

        # Slicing for zoom: (Height, Width, Channel)
        # We take a 400x400 square and only the first color channel (0:1)
        # to match the expected shape (400, 400, 1)
        zoomed = img[100:500, 450:850, 0:1]

        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)

        # Display the image with axis scales
        plt.imshow(zoomed, cmap='gray')
        plt.title("Zoomed Raccoon")
        plt.xlabel("X-axis")
        plt.ylabel("Y-axis")
        plt.show()

    except Exception as e:
        # Subject requires no abrupt stops and clear error messages
        print(f"An error occurred during zooming: {e}")


if __name__ == "__main__":
    main()