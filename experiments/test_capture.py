import time

import cv2

from core.session import GameSession
from core.capture import CaptureController

session = GameSession.discover()

print(f"Session: {session}")

with CaptureController(session.pipewire_node) as capture:
    for i in range(10):
        start = time.perf_counter()

        frame = capture.get_frame()

        elapsed = (time.perf_counter() - start) * 1000

        print(
            f"Frame {i}: "
            f"shape={frame.shape}, "
            f"mean={frame.mean():.2f}, "
            f"capture={elapsed:.2f} ms"
        )

        time.sleep(0.5)

    cv2.imwrite("experiments/capture.png", frame)
