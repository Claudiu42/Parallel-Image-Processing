import sys
from PIL import Image

def get_smart_crop(img_path):
    img = Image.open(img_path).convert("RGB")
    # Convert to grayscale and threshold to find non-white areas
    gray = img.convert("L")
    bw = gray.point(lambda x: 0 if x > 240 else 255, '1')
    bbox = bw.getbbox()
    return bbox

import os
d = '/home/claudiu/Licenta/documentatie/Documentatie_latex/imagini/'
for f in ['ss_ui_init.png', 'ui_dash_results.png', 'ui_processing.png', 'showcase_combined.png']:
    bbox = get_smart_crop(d+f)
    print(f"{f}: size {Image.open(d+f).size}, non-white bbox {bbox}")
