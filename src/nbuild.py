import os, sys
from PIL import Image
import nled, kombo
out = sys.argv[1]
for name, fn, folder in nled.SCENES:
    os.makedirs(os.path.join(out, folder), exist_ok=True)
    fr, d = fn()
    kombo.write(os.path.join(out, folder, name + ".gif"), fr, [d] * len(fr))
