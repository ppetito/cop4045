"""p4_Petito_Peter.py

Project: COP 4045 Homework 4 - Problem 4 (Miniature Effect)
Created by Peter Petito on 12/02/2026

Applies a miniature (tilt-shift) effect to a photo by splitting it into
equal horizontal slices and blurring each slice more the farther it is
from the in-focus slice. Uses the image load/save and blurring functions
from image_blur.py (posted on Canvas), which must be in the same folder.
"""

import numpy as np

from image_blur import fmt_save_filename, image_load, image_save, img_blur

PHOTO_FILE = "Grand_Teton-800-480.jpg"


def blur_size(distance, max_distance, max_size):
    """Returns the odd blurring grid size for a slice.

    The size grows linearly from 1 (no blurring) for the in-focus slice to
    max_size for the slice farthest from it.

    Args:
        distance: Number of slices between this slice and the in-focus one.
        max_distance: The largest such distance in the image.
        max_size: Odd grid size used for the farthest slice.

    Returns:
        An odd integer size >= 1.
    """
    if max_distance == 0:
        return 1
    size = int(round(1 + (max_size - 1) * distance / max_distance))
    if size % 2 == 0:  # the blurring grid must have a center pixel
        size += 1
    return size


def img_miniature(img, slices=12, focus=0.65, max_size=31):
    """Applies the miniature effect to an image.

    The image is split into equal horizontal slices. The slice containing
    the focus row stays sharp, and the other slices are blurred with
    img_blur using square grids of ones whose size increases with the
    distance from the focus slice, up to max_size x max_size.

    Args:
        img: Image ndarray with shape (height, width, 3), from image_load.
        slices: Number of horizontal slices; at least 3.
        focus: Position of the in-focus slice as a fraction of the image
            height (0.0 is the top, 1.0 is the bottom).
        max_size: Odd size of the blurring grid for the most blurred slice.

    Returns:
        A new image ndarray with the same shape as img.

    Raises:
        ValueError: If slices < 3 or focus is not between 0 and 1.
    """
    if slices < 3:
        raise ValueError("the miniature effect needs at least 3 slices")
    if not 0.0 <= focus <= 1.0:
        raise ValueError("focus must be between 0.0 and 1.0")

    height = img.shape[0]
    bounds = np.linspace(0, height, slices + 1).astype(int)  # slice edges
    focus_slice = min(int(focus * slices), slices - 1)
    max_distance = max(focus_slice, slices - 1 - focus_slice)

    result = np.array(img[:, :, :3], dtype=np.uint8)  # copy, RGB only
    for i in range(slices):
        size = blur_size(abs(i - focus_slice), max_distance, max_size)
        if size == 1:
            continue  # in-focus slice: keep it sharp
        top, bottom = bounds[i], bounds[i + 1]
        # Blur a strip padded by half the grid size so pixels near the slice
        # edges are averaged with their real neighbors, then keep the slice.
        pad = size // 2
        strip_top = max(0, top - pad)
        strip_bottom = min(height, bottom + pad)
        strip = img_blur(img[strip_top:strip_bottom, :, :3],
                         np.ones((size, size)))
        result[top:bottom] = strip[top - strip_top:bottom - strip_top]
    return result


def main():
    """Loads a photo, applies the miniature effect, and saves the result."""
    img = image_load(PHOTO_FILE)
    mini = img_miniature(img, slices=12, focus=0.65, max_size=31)
    saved_filename = fmt_save_filename(PHOTO_FILE, "miniature")
    image_save(saved_filename, mini)
    print("File {} with miniature effect saved to {}.".format(
        PHOTO_FILE, saved_filename))


if __name__ == "__main__":
    main()
