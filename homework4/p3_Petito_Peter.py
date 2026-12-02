"""p3_Petito_Peter.py

Project: COP 4045 Homework 4 - Problem 3 (Fade to Black and White)
Created by Peter Petito on 12/02/2026

Modified version of animation-transition.py that animates a smooth
transition from a color image to its black-and-white (grayscale)
version and back to the original color image.

Run from the command line (not Spyder):
    python p3_Petito_Peter.py [image_file]
"""

import sys

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np

DEFAULT_IMAGE = "florida-keys-800-480.jpg"


def image_load(filename):
    """Loads an image file into an ndarray."""
    return plt.imread(filename)


def convert_bw(img):
    """Converts a color image to its black-and-white (grayscale) version.

    Each pixel [r, g, b] becomes [a, a, a], where a is the np.uint8 average
    of r, g and b. Uses only numpy functions and broadcasting, no loops.

    Args:
        img: ndarray with shape (height, width, 3) and dtype np.uint8.

    Returns:
        ndarray with shape (height, width, 3) and dtype np.uint8.
    """
    # Average along the color axis: shape (height, width).
    avg = np.mean(img, axis=2).astype(np.uint8)
    # Add a third axis -> shape (height, width, 1), then broadcast it against
    # a (1, 1, 3) array of ones -> shape (height, width, 3).
    return avg[:, :, np.newaxis] * np.ones((1, 1, 3), dtype=np.uint8)


def image_gen(filename, steps=30):
    """Generator for image arrays fading from color to B/W and back.

    Args:
        filename: Name of the color image file.
        steps: Number of frames for each direction of the transition.

    Yields:
        ndarray images between the color and the B/W version, repeated
        forever.
    """
    img_color = image_load(filename)
    img_bw = convert_bw(img_color)

    # s varies from 0 to 1 (color -> B/W) and then back to 0 (B/W -> color).
    svalues = np.hstack([np.linspace(0.0, 1.0, steps),
                         np.linspace(1.0, 0.0, steps)])

    # Build the list of frames once so they don't have to be recomputed.
    images = [np.uint8(img_color * (1.0 - s) + img_bw * s) for s in svalues]

    while True:  # repeat all frames in a loop
        for img in images:
            yield img


def main():
    """Displays the color to B/W to color animation."""
    filename = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_IMAGE

    fig = plt.figure()
    # Create the image plot, starting with the original color image.
    im = plt.imshow(image_load(filename), interpolation="none", animated=True)
    imggen = image_gen(filename, steps=30)

    def updatefig(*args):
        """Called by FuncAnimation for each frame; shows the next image."""
        im.set_array(next(imggen))
        return (im,)

    # Call updatefig every 60 ms. Keep a reference so it isn't
    # garbage-collected before plt.show().
    ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False,
                                  cache_frame_data=False)
    plt.title("Fade to Black and White")
    plt.axis("off")
    plt.show()
    return ani


if __name__ == "__main__":
    main()
