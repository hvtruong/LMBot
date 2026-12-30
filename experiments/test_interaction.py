import time

import cv2
import numpy as np

from core.session import GameSession
from core.capture import CaptureController
from core.input import InputController


def main():
    session = GameSession.discover()

    print(f"Session: {session}")

    with (
        CaptureController(session.pipewire_node) as capture,
        InputController(session.display) as controller,
    ):
        before = capture.get_frame()

        cv2.imwrite("experiments/before.png", before)

        x = int(input("Click X: "))
        y = int(input("Click Y: "))

        controller.click(x, y)

        time.sleep(2)

        after = capture.get_frame()

        cv2.imwrite("experiments/after.png", after)

        difference = cv2.absdiff(before, after)

        changed_pixels = np.any(difference > 10, axis=2)
        changed_ratio = changed_pixels.mean()

        print(f"Changed pixels: {changed_ratio:.2%}")
        print(f"Mean difference: {difference.mean():.2f}")

        cv2.imwrite("experiments/difference.png", difference)


if __name__ == "__main__":
    main()
