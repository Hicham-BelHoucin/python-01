import numpy as np
import matplotlib.pyplot as plt


def ft_invert(array) -> np.array:
    """
    Inverts the color of the image received.
    Allowed operators: =, +, -, *
    """
    # Inversion: 255 - current_value
    res = 255 - array
    plt.imshow(res)
    plt.show()
    return res


def ft_red(array) -> np.array:
    """
    Applies a red filter to the image.
    Allowed operators: =, *
    """
    # Keep Red (channel 0), zero out Green (1) and Blue (2)
    # Using *= 1 for Red and *= 0 for others to stick to allowed operators
    res = array.copy()
    res[:, :, 1] = res[:, :, 1] * 0
    res[:, :, 2] = res[:, :, 2] * 0
    plt.imshow(res)
    plt.show()
    return res


def ft_green(array) -> np.array:
    """
    Applies a green filter to the image.
    Allowed operators: =, -
    """
    # Keep Green (channel 1), remove Red (0) and Blue (2)
    # Using -= current_value to set them to zero
    res = array.copy()
    res[:, :, 0] = res[:, :, 0] - res[:, :, 0]
    res[:, :, 2] = res[:, :, 2] - res[:, :, 2]
    plt.imshow(res)
    plt.show()
    return res


def ft_blue(array) -> np.array:
    """
    Applies a blue filter to the image.
    Allowed operators: =
    """
    # Keep Blue (channel 2), set others to 0 using only assignment
    res = array.copy()
    res[:, :, 0] = 0
    res[:, :, 1] = 0
    plt.imshow(res)
    plt.show()
    return res


def ft_grey(array) -> np.array:
    """
    Applies a grey filter to the image.
    Allowed operators: =, /
    """
    # Simple grayscale: average of channels or picking one
    # Picking Red channel and duplicating across all 3
    red_channel = array[:, :, 0] / 1
    # Create 3D array by repeating the 2D channel
    res = np.stack([red_channel, red_channel, red_channel], axis=2)
    # Convert to uint8 to ensure it displays correctly as an image
    res = res.astype(np.uint8)
    plt.imshow(res)
    plt.show()
    return res