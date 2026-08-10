import numpy as np
from PIL import Image
import shutil
import sys

input_img_path = sys.argv[1]
original_dest = 'imagini/ui_original.png'
processed_dest = 'imagini/ui_processed.png'

# Copy the original image
shutil.copy(input_img_path, original_dest)

# Open the image, convert to Grayscale for Sobel
img = Image.open(original_dest).convert('L')
img_np = np.array(img, dtype=np.float32)

# NumPy sliced Sobel
sobelx = np.zeros_like(img_np)
sobely = np.zeros_like(img_np)

sobelx[1:-1, 1:-1] = (img_np[:-2, 2:] - img_np[:-2, :-2]) + 2*(img_np[1:-1, 2:] - img_np[1:-1, :-2]) + (img_np[2:, 2:] - img_np[2:, :-2])
sobely[1:-1, 1:-1] = (img_np[2:, :-2] - img_np[:-2, :-2]) + 2*(img_np[2:, 1:-1] - img_np[:-2, 1:-1]) + (img_np[2:, 2:] - img_np[:-2, 2:])

sobel_mag = np.hypot(sobelx, sobely)
sobel_mag = np.uint8(255 * sobel_mag / np.max(sobel_mag))

processed_img = Image.fromarray(sobel_mag)
processed_img.save(processed_dest)

print("Images generated successfully!")
