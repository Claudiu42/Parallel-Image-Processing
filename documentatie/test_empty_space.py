import sys
from PIL import Image, ImageChops

def print_bbox(img_path):
    img = Image.open(img_path).convert("RGBA")
    # To find empty space, we can create a bounding box of the non-white regions
    bg = Image.new(img.mode, img.size, img.getpixel((0,0)))
    diff = ImageChops.difference(img, bg)
    diff = ImageChops.add(diff, diff, 2.0, -100)
    bbox = diff.getbbox()
    print(f"{os.path.basename(img_path)}: original size {img.size}, content bbox {bbox}")

import os
d = '/home/claudiu/Licenta/documentatie/Documentatie_latex/imagini/'
for f in ['ss_ui_init.png', 'ui_dash_results.png', 'ui_processing.png', 'showcase_combined.png']:
    print_bbox(d+f)
