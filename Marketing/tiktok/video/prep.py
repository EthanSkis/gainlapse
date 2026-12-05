"""Builds the generated assets the video pages use. Run from this folder: python3 prep.py"""
import os, shutil
import numpy as np
from PIL import Image

R = '../../..'
os.makedirs('assets', exist_ok=True); os.makedirs('fonts', exist_ok=True)
cap = f'{R}/Marketing/app-store/captures'
shutil.copy(f'{cap}/home.png', 'assets/home.png')
shutil.copy(f'{R}/Gainlapse/Assets.xcassets/AppIcon.appiconset/icon.png', 'assets/icon.png')
for w in ['Medium', 'SemiBold', 'Bold', 'ExtraBold']:  # Inter, from the system fonts
    shutil.copy(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', f'fonts/Inter-{w}.otf')

# Home + weight captures stitched into one scrolling strip (seam found by row matching)
h = Image.open(f'{cap}/home.png').convert('RGB'); w = Image.open(f'{cap}/weight.png').convert('RGB')
H, W = np.asarray(h).astype(int), np.asarray(w).astype(int)
best = min(((np.abs(H[a:a+6, 60:1140] - W[b:b+6, 60:1140]).mean(), a, b) for a in range(1700, 1800) for b in range(780, 900)))
_, hy, wy = best
t = Image.new('RGB', (1206, hy + 2622 - wy)); t.paste(h.crop((0, 0, 1206, hy)), (0, 0)); t.paste(w.crop((0, wy, 1206, 2622)), (0, hy))
t.save('assets/scroll.png')

# Four badly lit versions of one sample photo for the Wrapped "different lighting" card
im = Image.open(f'{R}/Marketing/app-store/sample-photos/3.jpg').convert('RGB')
iw, ih = im.size; im = im.crop((0, 0, iw, int(iw * 1.15))).resize((600, 690))
def tint(mul, add, bright, contrast):
    a = (np.asarray(im).astype(float) - 128) * contrast + 128
    return Image.fromarray(np.clip(a * np.array(mul) * bright + np.array(add), 0, 255).astype('uint8'))
tint((0.55, 0.68, 1.0), (0, 4, 18), 0.42, 0.85).save('assets/p1.jpg', quality=92)
tint((1.15, 0.92, 0.55), (10, 0, 0), 1.0, 1.1).save('assets/p2.jpg', quality=92)
tint((1, 1, 1), (70, 70, 70), 1.35, 0.6).save('assets/p3.jpg', quality=92)
tint((1.2, 0.55, 0.6), (8, 0, 4), 0.8, 1.2).save('assets/p4.jpg', quality=92)
print('assets ready')
