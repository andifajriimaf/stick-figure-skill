"""Save a contact sheet of frames from a rendered video so an agent can check it visually.

    python scripts/contact_sheet.py media/videos/x/480p15/Scene.mp4 --every 2 -o sheet.png
"""
import argparse

import av
from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--every", type=float, default=2.0, help="seconds between frames")
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--width", type=int, default=240, help="thumbnail width in px")
    ap.add_argument("-o", "--out", default="contact_sheet.png")
    a = ap.parse_args()

    thumbs, next_t = [], 0.0
    with av.open(a.video) as box:
        stream = box.streams.video[0]
        for frame in box.decode(stream):
            t = float(frame.pts * stream.time_base)
            if t + 1e-6 < next_t:
                continue
            img = frame.to_image()
            img.thumbnail((a.width, a.width * 4))
            ImageDraw.Draw(img).text((6, 6), f"{t:.1f}s", fill=(255, 0, 0))
            thumbs.append(img)
            next_t += a.every

    if not thumbs:
        raise SystemExit("no frames decoded")
    w, h = thumbs[0].size
    rows = (len(thumbs) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (w * min(a.cols, len(thumbs)), h * rows), "white")
    for i, im in enumerate(thumbs):
        sheet.paste(im, ((i % a.cols) * w, (i // a.cols) * h))
    sheet.save(a.out)
    print(f"{len(thumbs)} frames -> {a.out}")


if __name__ == "__main__":
    main()
