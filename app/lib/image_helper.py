
from PIL import Image
import numpy as np

### Takes an image and creates a configurable number of vertical slices
# Todo: Configurable for horizontal
def slice_image(image, num_slices=0):
    if image is None:
        raise ValueError("There is no image to process")
    
    results = []
    image_array = np.array(image)
    total_width = image_array.shape[1]
    slice_width = total_width // (num_slices + 1)

    for i in range(num_slices):
        start = slice_width * i
        end = (start + slice_width) if (start+slice_width < total_width) else total_width
        sliced_array = image_array[:, start:end]
        sliced_image = Image.fromarray(sliced_array)
        results.append(sliced_image)
    return results

### Trims horizontal or vertical whitespace from an image
# Todo: Trim both vertical and horizontal
def trim_image(image, vertical=True, tolerance=15):
    if image is None:
        raise ValueError("There is no image to process")
    if tolerance not in range(0,254):
        raise ValueError("Tolerance must be between 0 (perfect white match) and 254 (everything but black)")
    
    image_data = image.getdata()

    # Function to check if a row or column contains only whitespace pixels
    def is_whitespace(data, tolerance):
        return all(((sum(pixel) / len(pixel)) >= 255-tolerance) for pixel in data)

    # Trim horizontally
    if vertical:
        top, bottom = 0, image.height - 1
        while top < bottom and is_whitespace([image_data[x] for x in range(top * image.width, (top + 1) * image.width)], tolerance):
            top += 1
        while bottom > top and is_whitespace([image_data[x] for x in range(bottom * image.width, (bottom + 1) * image.width)], tolerance):
            bottom -= 1
        image = image.crop((0, top, image.width, bottom + 1))

    # Trim vertically
    else:
        left, right = 0, image.width - 1
        while left < right and is_whitespace([image_data[x] for x in range(left, len(image_data), image.width)], tolerance):
            left += 1
        while right > left and is_whitespace([image_data[x] for x in range(right, len(image_data), image.width)], tolerance):
            right -= 1
        image = image.crop((left, 0, right + 1, image.height))

    return image

# Gets the percentage of whitespace that exists on the top and bottom of each slice
# Todo: Check that the slice doesn't have any whitespace "in the middle"
def get_slice_whitespace(slice, tolerance=0):
    slice = slice.convert('L')
    height = slice.height

    need_top = True
    top_pixel, bottom_pixel = 0, 0

    for h in range(height):
        if need_top:
            if slice.getpixel((0, h)) < (255 - tolerance):
                top_pixel = h
                need_top = False
        else:
            if slice.getpixel((0, h)) > (255 - tolerance): 
                bottom_pixel = h
                break
    return (top_pixel / height), 1 - (bottom_pixel / height)