"""Extract evenly spaced frames from reference videos (screen recordings, reels)
so an agent can actually look at them before designing.

Usage:
  pip install opencv-python-headless
  python extract_video_frames.py <folder-with-mp4s> [frames_per_video=12] [out=tmp_frames]

Writes <out>/<video-index>/frame_XX.jpg, long side 540 px, and prints the
index -> filename mapping with duration.
"""
import sys
from pathlib import Path

import cv2

src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
out = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("tmp_frames")

for i, video in enumerate(sorted(src.glob("*.mp4"))):
    cap = cv2.VideoCapture(str(video))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    dest = out / str(i)
    dest.mkdir(parents=True, exist_ok=True)
    print(f"[{i}] {video.name}: {total} frames, {total / fps:.1f}s")
    for k in range(n):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (k + 0.5) / n))
        ok, frame = cap.read()
        if not ok:
            continue
        h, w = frame.shape[:2]
        s = 540 / max(h, w)
        frame = cv2.resize(frame, (int(w * s), int(h * s)))
        cv2.imwrite(str(dest / f"frame_{k:02d}.jpg"), frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
    cap.release()
