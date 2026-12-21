#!/usr/bin/env python3
"""make_masks.py <img_dir> <mask_dir> - subject masks for render_v2.py parallax.
Needs: pip install rembg onnxruntime (model isnet-general-use downloads on first run)."""
import sys, os, glob
from rembg import new_session, remove
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
s = new_session('isnet-general-use')
for f in sorted(glob.glob(os.path.join(src, 's[0-9][0-9].jpg'))):
    n = os.path.basename(f)[1:3]
    remove(Image.open(f), session=s, only_mask=True).save(os.path.join(dst, f'm{n}.png'))
    print('mask', n, flush=True)
