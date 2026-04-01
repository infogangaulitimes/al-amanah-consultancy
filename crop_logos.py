import sys
from PIL import Image

def autocrop_image(img_path, out_path):
    img = Image.open(img_path).convert("RGBA")
    data = img.load()
    width, height = img.size

    # Find bounding box of non-white
    min_x, min_y = width, height
    max_x = max_y = 0

    for y in range(height):
        for x in range(width):
            r, g, b, a = data[x, y]
            # Threshold for "not background" (white or near-white)
            if not (r > 240 and g > 240 and b > 240):
                if x < min_x: min_x = x
                if y < min_y: min_y = y
                if x > max_x: max_x = x
                if y > max_y: max_y = y

    # Add a small 10px padding
    pad = 10
    min_x = max(0, min_x - pad)
    min_y = max(0, min_y - pad)
    max_x = min(width, max_x + pad)
    max_y = min(height, max_y + pad)

    if max_x > min_x and max_y > min_y:
        cropped = img.crop((min_x, min_y, max_x, max_y))
        cropped.save(out_path)
    else:
        # If we couldn't find a bounding box, just save as-is
        img.save(out_path)

if __name__ == "__main__":
    autocrop_image("logo_india.png", "logo_india_cropped.png")
    autocrop_image("logo_emigrate.jpg", "logo_emigrate_cropped.png")
    autocrop_image("logo_oman.jpg", "logo_oman_cropped.png")
    autocrop_image("logo_bahrain.png", "logo_bahrain_cropped.png")
    print("Cropped successfully")
