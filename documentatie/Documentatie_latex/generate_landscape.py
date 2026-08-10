import urllib.request
import numpy as np
from PIL import Image

# Download a landscape image
url = "https://images.unsplash.com/photo-1506744626753-efa7df4c482c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as response:
    img_data = response.read()

with open('imagini/ui_original.png', 'wb') as f:
    f.write(img_data)

img = Image.open('imagini/ui_original.png').convert('L')
img_np = np.array(img, dtype=np.float32)

# NumPy sliced Sobel
sobelx = np.zeros_like(img_np)
sobely = np.zeros_like(img_np)

sobelx[1:-1, 1:-1] = (img_np[:-2, 2:] - img_np[:-2, :-2]) + 2*(img_np[1:-1, 2:] - img_np[1:-1, :-2]) + (img_np[2:, 2:] - img_np[2:, :-2])
sobely[1:-1, 1:-1] = (img_np[2:, :-2] - img_np[:-2, :-2]) + 2*(img_np[2:, 1:-1] - img_np[:-2, 1:-1]) + (img_np[2:, 2:] - img_np[:-2, 2:])

sobel_mag = np.hypot(sobelx, sobely)
sobel_mag = np.uint8(255 * sobel_mag / np.max(sobel_mag))

processed_img = Image.fromarray(sobel_mag)
processed_img.save('imagini/ui_processed.png')

print("Images generated successfully!")
