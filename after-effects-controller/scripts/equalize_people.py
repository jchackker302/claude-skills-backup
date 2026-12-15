"""Equalize people PNG body heights (cap/head to feet) so AE layers stay at one scale.
usage: python equalize_people.py OUT_DIR TARGET_PX file.png[:headrow] ...
headrow = optional manual head-top row (use for flag carriers: flag cloth sits above the head)."""
import sys, os
import numpy as np
from PIL import Image

out, target = sys.argv[1], float(sys.argv[2])
os.makedirs(out, exist_ok=True)
for arg in sys.argv[3:]:
    path, _, head = arg.partition(':')
    im = Image.open(path).convert('RGBA')
    a = np.array(im)[:, :, 3] > 20
    rows = np.where(a.any(1))[0]
    top = int(head) if head else rows[0]
    h = rows[-1] - top + 1
    s = target / h
    name = os.path.splitext(os.path.basename(path))[0] + '_eq.png'
    im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).save(os.path.join(out, name))
    print(name, 'body', h, 'scale', round(s, 3))
