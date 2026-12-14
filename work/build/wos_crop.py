# -*- coding: utf-8 -*-
"""Crop and lightly enhance the Web of Science screenshots supplied by the user."""
import os
from PIL import Image, ImageEnhance

SRC = r"C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\attachments\v1\objects"
# sha -> (filename on disk for me)
files = {
    "search":   "d8/d8fbb973bd1f521c30c522ac4a5b19353c135ef9aabba09e61ee48391c8b8c30",
    "results":  "01/012dd24d1c1426ecb58e23e96df3d26c5cc6ecd659b59e156c48f231725fb4b2",
    "subjects": "0f/0f0e31afb666178c0f9bfe125f788563c5d7e7e7d3912d48d93c112166e77d6b",
    "authors":  "1a/1afd6badad88ac1d83f0d681fc54c816bf4c300f3e15f3a5477756b51c660a8b",
    "years":    "ef/ef0e2ae3b635c3faf1a0b66e05c3525aa7c2b9504bde2b6c5062d07f4d69ec9c",
}
boxes = {
    "search":   (432, 248, 1638, 640),
    "results":  (138, 28, 1958, 902),
    "subjects": (232, 168, 1898, 1012),
    "authors":  (232, 168, 1898, 1012),
    "years":    (148, 0, 1898, 1058),
}
os.makedirs("work/wos", exist_ok=True)
for key, rel in files.items():
    path = os.path.join(SRC, rel.replace("/", os.sep))
    im = Image.open(path).convert("RGB")
    crop = im.crop(boxes[key])
    crop = ImageEnhance.Contrast(crop).enhance(1.10)
    crop = ImageEnhance.Color(crop).enhance(1.45)
    # very light sharpen so small axis labels survive downscaling
    crop = ImageEnhance.Sharpness(crop).enhance(1.15)
    out = "work/wos/%s.png" % key
    crop.save(out)
    print(key, im.size, "->", crop.size, round(crop.size[0] / crop.size[1], 3))
